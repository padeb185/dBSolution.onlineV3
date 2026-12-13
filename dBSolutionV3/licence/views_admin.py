"""
Facturation des licences – administration de la plateforme (superadministrateurs) :
vue d'ensemble des sociétés, tarif, licence d'une société (dates, prix, paiements, factures, rappels).
"""
import uuid
from datetime import date
from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Max
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .etat import etat_societe
from .models import (FactureLicence, LicenceSociete, PeriodeLicence, StatutPaiementLicence, TarifLicence)
from .prix import prix_societe


def est_superadmin(user):
    return user.is_authenticated and user.is_staff and user.is_superuser


def superadmin(vue):
    return never_cache(login_required(user_passes_test(est_superadmin)(vue)))


def _societes():
    from django.conf import settings
    from django_tenants.utils import get_public_schema_name
    from societe.models import Societe
    exclus = {get_public_schema_name(), getattr(settings, "PARTICULIERS_SCHEMA", "particuliers")}
    return Societe.objects.exclude(schema_name__in=exclus).order_by("nom")


def _decimal(valeur, defaut=None):
    v = (valeur or "").replace(",", ".").replace(" ", "").strip()
    if not v:
        return defaut
    try:
        d = Decimal(v)
    except InvalidOperation:
        raise ValueError(valeur)
    if d < 0:
        raise ValueError(valeur)
    return d.quantize(Decimal("0.01"))


def _date(valeur):
    v = (valeur or "").strip()
    if not v:
        return None
    return date.fromisoformat(v)


@superadmin
def facturation_liste(request):
    tarif = TarifLicence.courant()
    licences = {l.societe_id: l for l in LicenceSociete.objects.all()}
    dernieres = dict(FactureLicence.objects.filter(statut="paid").values("licence__societe_id")
                     .annotate(d=Max("date")).values_list("licence__societe_id", "d"))
    from django.db.models import Count, Q
    from utilisateurs.models import Utilisateur
    from .prix import modules_factures
    actifs = dict(Utilisateur.objects.filter(is_active=True, is_superuser=False).values("societe_id")
                  .annotate(n=Count("id")).values_list("societe_id", "n"))
    lignes, mrr, a_relancer = [], Decimal("0"), 0
    filtre = request.GET.get("filtre") or ""
    for s in _societes():
        lic = licences.get(s.pk)
        if lic is not None:
            s.licence = lic          # évite une requête par société
        et = etat_societe(s)
        p = prix_societe(s, tarif)
        if lic and lic.facturation_active:
            mrr += p["annuel"] / 12 if lic.periode == PeriodeLicence.ANNUELLE else p["mensuel"]
            if et.a_payer:
                a_relancer += 1
        ligne = {"societe": s, "licence": lic, "etat": et, "prix": p, "derniere": dernieres.get(s.pk),
                 "actifs": actifs.get(s.pk, 0), "nb_modules": len(modules_factures(s))}
        if filtre == "facturees" and not (lic and lic.facturation_active):
            continue
        if filtre == "a_payer" and not (lic and lic.facturation_active and et.a_payer):
            continue
        lignes.append(ligne)
    return render(request, "licence/admin/liste.html", {
        "lignes": lignes, "tarif": tarif, "mrr": mrr.quantize(Decimal("0.01")), "arr": (mrr * 12).quantize(Decimal("0.01")),
        "a_relancer": a_relancer, "filtre": filtre,
        "nb_facturees": sum(1 for l in licences.values() if l.facturation_active),
        "stripe": _etat_stripe(),
    })


def _etat_stripe():
    from . import reglages
    return {"configure": bool(reglages.cle_secrete()), "mode": reglages.mode(), "source": reglages.source()}


@superadmin
def facturation_tarif(request):
    from societe.modules import MODULES
    tarif = TarifLicence.objects.order_by("-modifie_le").first() or TarifLicence()
    if request.method == "POST":
        try:
            tarif.devise = (request.POST.get("devise") or "EUR").strip().upper()[:3] or "EUR"
            tarif.prix_base_mensuel = _decimal(request.POST.get("prix_base_mensuel"), Decimal("0"))
            tarif.prix_utilisateur_mensuel = _decimal(request.POST.get("prix_utilisateur_mensuel"), Decimal("0"))
            tarif.prix_module_mensuel = _decimal(request.POST.get("prix_module_mensuel"), Decimal("0"))
            remise = _decimal(request.POST.get("remise_annuelle"), Decimal("0"))
            if remise > 100:
                raise ValueError(remise)
            tarif.remise_annuelle = remise
            tarif.jours_grace = max(int(request.POST.get("jours_grace") or 0), 0)
            tarif.libre_service = request.POST.get("libre_service") == "on"
            tarif.utilisateurs_max_libre_service = max(int(request.POST.get("utilisateurs_max_libre_service") or 0), 1)
            particuliers = {}
            for code in MODULES:
                v = _decimal(request.POST.get(f"module_{code}"))
                if v is not None:
                    particuliers[code] = str(v)
            tarif.prix_par_module = particuliers
        except (ValueError, TypeError):
            messages.error(request, _("Une valeur est invalide : utilisez des nombres positifs (remise de 0 à 100 %)."))
        else:
            tarif.save()
            messages.success(request, _("Tarif enregistré. Les abonnements Stripe en cours gardent leur prix tant "
                                        "qu'ils ne sont pas mis à jour (bouton « Mettre l'abonnement à jour »)."))
            return redirect("licence:admin_tarif")
    from societe.modules import DEPENDANCES
    modules = [{"code": c, "libelle": v[0], "description": v[1], "prix": (tarif.prix_par_module or {}).get(c, ""),
                "requiert": [MODULES[d][0] for d in DEPENDANCES.get(c, []) if d in MODULES]} for c, v in MODULES.items()]
    return render(request, "licence/admin/tarif.html", {"tarif": tarif, "modules": modules})


@superadmin
def facturation_societe(request, pk):
    from societe.models import Societe
    societe = get_object_or_404(_societes(), pk=pk)
    licence, _cree = LicenceSociete.objects.get_or_create(societe=societe)
    if request.method == "POST":
        action = request.POST.get("action")
        try:
            if action == "licence":
                licence.facturation_active = request.POST.get("facturation_active") == "on"
                licence.libre_service_bloque = request.POST.get("libre_service_bloque") == "on"
                periode = request.POST.get("periode")
                if periode in PeriodeLicence.values:
                    licence.periode = periode
                licence.date_fin = _date(request.POST.get("date_fin"))
                statut = request.POST.get("statut_paiement")
                if statut in StatutPaiementLicence.values:
                    licence.statut_paiement = statut
                licence.prix_mensuel_personnalise = _decimal(request.POST.get("prix_mensuel_personnalise"))
                licence.email_facturation = (request.POST.get("email_facturation") or "").strip()[:254]
                licence.remarques = (request.POST.get("remarques") or "").strip()
                licence.full_clean(exclude=["societe"])
                licence.save()
                essai = request.POST.get("on_trial") == "on"
                Societe.objects.filter(pk=societe.pk).update(
                    on_trial=essai, paid_until=licence.date_fin or societe.paid_until)
                messages.success(request, _("Licence de %(s)s enregistrée.") % {"s": societe.nom})
            elif action == "paiement":
                montant = _decimal(request.POST.get("montant"))
                jour = _date(request.POST.get("date")) or date.today()
                jusqu = _date(request.POST.get("jusqu_au"))
                if not montant:
                    raise ValueError("montant")
                ttc = montant
                FactureLicence.objects.create(
                    licence=licence, stripe_facture=f"manuel-{uuid.uuid4().hex[:20]}",
                    numero=(request.POST.get("numero") or "").strip()[:64], date=jour,
                    periode_debut=_date(request.POST.get("depuis")), periode_fin=jusqu,
                    devise=TarifLicence.courant().devise, montant_ht=_decimal(request.POST.get("montant_ht"), ttc),
                    montant_tva=(ttc - (_decimal(request.POST.get("montant_ht"), ttc))).quantize(Decimal("0.01")),
                    montant_ttc=ttc, statut="paid")
                if jusqu and (licence.date_fin is None or jusqu > licence.date_fin):
                    licence.date_fin = jusqu
                licence.statut_paiement = StatutPaiementLicence.OK
                licence.lecture_seule_depuis = None
                licence.save()
                if licence.date_fin:
                    Societe.objects.filter(pk=societe.pk).update(paid_until=licence.date_fin, on_trial=False)
                messages.success(request, _("Paiement enregistré."))
            elif action == "tarif":
                from .models import TarifSociete
                from societe.modules import MODULES
                ts, _c = TarifSociete.objects.get_or_create(licence=licence)
                ts.actif = request.POST.get("tarif_actif") == "on"
                ts.prix_base_mensuel = _decimal(request.POST.get("t_prix_base_mensuel"))
                ts.prix_utilisateur_mensuel = _decimal(request.POST.get("t_prix_utilisateur_mensuel"))
                ts.prix_module_mensuel = _decimal(request.POST.get("t_prix_module_mensuel"))
                ts.remise_annuelle = _decimal(request.POST.get("t_remise_annuelle"))
                ts.remise_pourcentage = _decimal(request.POST.get("t_remise_pourcentage"), Decimal("0"))
                if (ts.remise_annuelle or 0) > 100 or ts.remise_pourcentage > 100:
                    raise ValueError("remise")
                ts.valable_jusqu_au = _date(request.POST.get("t_valable_jusqu_au"))
                ts.motif = (request.POST.get("t_motif") or "").strip()[:200]
                ts.prix_par_module = {c: str(v) for c in MODULES
                                      if (v := _decimal(request.POST.get(f"t_module_{c}"))) is not None}
                ts.full_clean(exclude=["licence"])
                ts.save()
                messages.success(request, _("Tarif de %(s)s enregistré. Un abonnement Stripe en cours garde son prix "
                                            "jusqu'à sa mise à jour (bouton « Mettre l'abonnement à jour »).") % {"s": societe.nom})
            elif action == "synchroniser":
                from . import services, stripe_api
                try:
                    if services.synchroniser_abonnement(licence):
                        messages.success(request, _("Abonnement Stripe mis à jour au prorata."))
                    else:
                        messages.info(request, _("Aucun abonnement actif à mettre à jour."))
                except stripe_api.ErreurStripe as e:
                    messages.error(request, str(e))
            elif action == "supprimer_paiement":
                FactureLicence.objects.filter(licence=licence, pk=request.POST.get("facture"),
                                              stripe_facture__startswith="manuel-").delete()
                messages.success(request, _("Paiement manuel supprimé (la date « payée jusqu'au » n'est pas "
                                            "modifiée)."))
        except (ValueError, TypeError):
            messages.error(request, _("Une valeur est invalide : vérifiez les montants et les dates."))
        except Exception as e:
            from django.core.exceptions import ValidationError
            if not isinstance(e, ValidationError):
                raise
            messages.error(request, "; ".join(e.messages))
        return redirect("licence:admin_societe", pk=societe.pk)
    societe.refresh_from_db()
    from societe.modules import MODULES
    from .models import TarifSociete
    general = TarifLicence.courant()
    ts = TarifSociete.objects.filter(licence=licence).first()
    particuliers_generaux = {str(k): v for k, v in (general.prix_par_module or {}).items()}
    modules_tarif = [{"code": c, "libelle": v[0],
                      "general": particuliers_generaux.get(c, general.prix_module_mensuel),
                      "societe": ((ts.prix_par_module or {}).get(c, "") if ts else "")} for c, v in MODULES.items()]
    return render(request, "licence/admin/societe.html", {
        "tarif_general": general, "tarif_societe": ts, "modules_tarif": modules_tarif,
        "societe": societe, "licence": licence, "etat": etat_societe(societe),
        "mensuel": prix_societe(societe, periode=PeriodeLicence.MENSUELLE),
        "annuel": prix_societe(societe, periode=PeriodeLicence.ANNUELLE),
        "factures": licence.factures.all(), "rappels": licence.rappels.all()[:30],
        "periodes": PeriodeLicence.choices, "statuts": StatutPaiementLicence.choices,
    })


@superadmin
def reglages_stripe(request):
    """Clés Stripe (test / production, chiffrées en base), secret du webhook, pays du vendeur, moyens de paiement."""
    from django.urls import reverse
    from . import reglages, stripe_api
    from .chiffrement import chiffrer, dechiffrer, masquer
    from .models import ModeStripe, ReglagesStripe
    r = ReglagesStripe.courant() or ReglagesStripe()
    if request.method == "POST":
        action = request.POST.get("action", "enregistrer")
        if action == "tester":
            try:
                compte = stripe_api.appel("GET", "account")
                nom = ((compte.get("settings") or {}).get("dashboard") or {}).get("display_name") or compte.get("id", "")
                messages.success(request, _("Connexion à Stripe réussie (mode %(mode)s) : compte « %(nom)s ».") % {
                    "mode": reglages.mode(), "nom": nom})
            except stripe_api.ErreurStripe as e:
                messages.error(request, _("Connexion à Stripe impossible : %(erreur)s") % {"erreur": e})
            return redirect("licence:admin_stripe")
        erreurs = []
        mode = request.POST.get("mode")
        if mode in ModeStripe.values:
            r.mode = mode
        champs = (("cle_test", "sk_test_", "rk_test_"), ("cle_production", "sk_live_", "rk_live_"),
                  ("webhook_test", "whsec_", None), ("webhook_production", "whsec_", None))
        for champ, prefixe, autre in champs:
            valeur = (request.POST.get(champ) or "").strip()
            if request.POST.get(f"effacer_{champ}") == "on":
                setattr(r, champ, "")
            elif valeur:
                if not (valeur.startswith(prefixe) or (autre and valeur.startswith(autre))):
                    erreurs.append(_("« %(champ)s » doit commencer par %(prefixe)s.") % {"champ": champ, "prefixe": prefixe})
                else:
                    setattr(r, champ, chiffrer(valeur))
        pays = (request.POST.get("pays_vendeur") or "").strip().upper()
        if len(pays) == 2 and pays.isalpha():
            r.pays_vendeur = pays
        else:
            erreurs.append(_("Pays du vendeur : code à deux lettres (ex. BE)."))
        r.carte = request.POST.get("carte") == "on"
        r.sepa = request.POST.get("sepa") == "on"
        if not (r.carte or r.sepa):
            erreurs.append(_("Choisissez au moins un moyen de paiement."))
        if erreurs:
            for e in erreurs:
                messages.error(request, e)
        else:
            r.modifie_par = getattr(request.user, "email", "") or ""
            r.save()
            try:
                from utilisateurs.models import UserLog
                UserLog.objects.create(utilisateur=request.user, action=f"Réglages Stripe modifiés (mode {r.mode})")
            except Exception:
                pass
            messages.success(request, _("Réglages Stripe enregistrés."))
        return redirect("licence:admin_stripe")
    from django.conf import settings
    cles = {c: masquer(dechiffrer(getattr(r, c))) for c in ("cle_test", "cle_production", "webhook_test", "webhook_production")}
    illisibles = [c for c in cles if getattr(r, c) and not cles[c]]
    return render(request, "licence/admin/stripe.html", {
        "r": r, "cles": cles, "illisibles": illisibles, "modes": ModeStripe.choices,
        "env_cle": masquer(getattr(settings, "STRIPE_SECRET_KEY", "")),
        "env_webhook": masquer(getattr(settings, "STRIPE_WEBHOOK_SECRET", "")),
        "etat": _etat_stripe(),
        "url_webhook": request.build_absolute_uri(reverse("stripe_webhook")),
        "evenements": ["checkout.session.completed", "invoice.paid", "invoice.payment_failed", "invoice.finalized",
                       "invoice.updated", "invoice.voided", "customer.subscription.created",
                       "customer.subscription.updated", "customer.subscription.deleted"],
    })
