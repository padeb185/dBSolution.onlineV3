"""
Caution d'une location (circuit ou route) et dommages constatés au retour.

  - réception : caisse (espèces) ou banque → 488000 Cautionnements reçus ;
  - dommages : liste des réparations (pièces + main-d'œuvre TVAC), puis facture de dommages ;
  - clôture : restitution du solde (caisse / banque) et retenue imputée sur la facture de dommages
    (paiement « Retenue sur la caution » : 488000 → 400000).
"""
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from .forms import CautionClotureForm, CautionReceptionForm, DommageLocationForm
from .models import EtatRetourMateriel, Location
from .views import _autorise, _log, _peut_facturer, _queryset

ACTION_CAUTION_RECUE = gettext_noop("Caution reçue")
ACTION_CAUTION_CLOTUREE = gettext_noop("Caution clôturée")
ACTION_CAUTION_ROUVERTE = gettext_noop("Caution rouverte")
ACTION_DOMMAGE = gettext_noop("Dommage de location")
ACTION_FACTURE_DOMMAGES = gettext_noop("Facture des dommages de location")
ACTION_MATERIEL = gettext_noop("Retour du matériel prêté")


def _montant(valeur):
    v = (valeur or "").replace(",", ".").replace(" ", "").strip()
    if not v:
        return None
    try:
        d = Decimal(v)
    except Exception:
        raise ValueError(_("Montant invalide."))
    if d < 0:
        raise ValueError(_("Montant invalide."))
    return d.quantize(Decimal("0.01"))


def enregistrer_retour_materiel(location, option, etat, utilisateur, remarque=None, montant=None):
    """
    Retour d'un matériel prêté : bon état, endommagé (montant de la réparation) ou manquant (valeur de
    remplacement × quantité par défaut). Un montant crée ou met à jour un dommage « Matériel prêté », repris
    dans la retenue sur la caution et la facture des dommages ; bon état ou retour annulé le supprime.
    """
    from .models import DommageLocation
    if etat not in EtatRetourMateriel.values and etat != "":
        raise ValueError(_("État inconnu."))
    option.etat_retour = etat
    option.rendu = etat in (EtatRetourMateriel.OK, EtatRetourMateriel.ENDOMMAGE)
    option.date_retour = timezone.now() if etat else None
    option.recupere_par = utilisateur if etat else None
    if remarque is not None:
        option.remarque = remarque[:255]
    option.save(update_fields=["etat_retour", "rendu", "date_retour", "recupere_par", "remarque"])

    if etat == EtatRetourMateriel.MANQUANT and montant is None and option.valeur_remplacement:
        montant = (option.valeur_remplacement * (option.quantite or 1)).quantize(Decimal("0.01"))
    existant = DommageLocation.objects.filter(location=location, option=option).first()
    if etat in (EtatRetourMateriel.ENDOMMAGE, EtatRetourMateriel.MANQUANT) and montant:
        description = (_("Matériel manquant : %(m)s") if etat == EtatRetourMateriel.MANQUANT
                       else _("Matériel endommagé : %(m)s")) % {
            "m": option.libelle + (f" (n° {option.numero_appareil})" if option.numero_appareil else "")}
        dommage = existant or DommageLocation(location=location, option=option)
        dommage.date_constat = timezone.localdate()
        dommage.categorie = DommageLocation.Categorie.MATERIEL
        dommage.description = description[:255]
        dommage.montant_pieces = montant
        dommage.montant_main_oeuvre = Decimal("0")
        dommage.save()
        return dommage
    if existant:
        existant.delete()
    return None


def _retour(location, request=None):
    suivant = request.POST.get("next") if request is not None else ""
    if suivant and suivant.startswith("/"):
        return redirect(suivant)
    return redirect("voiture_location:location_caution", location_id=location.pk)


def _erreurs(form):
    return " ".join(str(e) for erreurs in form.errors.values() for e in erreurs)


@never_cache
@login_required
def location_caution(request, location_id):
    if not _autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    location = get_object_or_404(_queryset(request), id=location_id)
    from facture.services import facturer_dommages, synchroniser_retenue_caution

    form_reception = CautionReceptionForm(instance=location, prefix="rec")
    form_cloture = CautionClotureForm(instance=location, prefix="clo", initial={
        "caution_retenue": location.caution_retenue or location.retenue_proposee,
        "caution_date_cloture": location.caution_date_cloture or timezone.localdate(),
        "caution_mode_restitution": location.caution_mode_restitution if location.caution_date_cloture
        else location.caution_mode,
    })
    form_dommage = DommageLocationForm(prefix="dom", initial={"date_constat": location.date_fin or timezone.localdate()})

    if request.method == "POST":
        action = request.POST.get("action")
        try:
            with transaction.atomic():
                if action == "restituer":
                    # Restitution intégrale depuis le détail de la location : tout est payé, état OK au retour
                    if location.caution_statut != "RECUE":
                        raise ValueError(_("La caution n'est pas en attente de restitution."))
                    raisons = location.blocages_restitution(Decimal("0"))
                    raisons += [str(p["libelle"]) for p in location.points_restitution if not p["ok"]
                                and str(p["libelle"]) not in " ".join(str(r) for r in raisons)]
                    if raisons:
                        raise ValueError(" ".join(str(r) for r in [_("Caution pas encore restituable :")] + raisons))
                    mode = request.POST.get("caution_mode_restitution") or location.caution_mode
                    if mode in dict(Location._meta.get_field("caution_mode_restitution").choices):
                        location.caution_mode_restitution = mode
                    location.caution_retenue = Decimal("0")
                    location.caution_motif = ""
                    location.caution_date_cloture = timezone.localdate()
                    location.save(update_fields=["caution_mode_restitution", "caution_retenue", "caution_motif",
                                                 "caution_date_cloture", "updated_at"])
                    synchroniser_retenue_caution(location)
                    _log(request.user, ACTION_CAUTION_CLOTUREE, location)
                    messages.success(request, _("Caution restituée : %(m)s € rendus au client (%(mode)s).") % {
                        "m": f"{location.caution_restituee:.2f}", "mode": location.get_caution_mode_restitution_display()})
                    return _retour(location, request)

                elif action == "encaisser":
                    # Paiement de la caution en un clic (jour de la location) : mode choisi, date du jour
                    if location.caution_date_cloture:
                        raise ValueError(_("La caution est clôturée : rouvrez-la avant de la modifier."))
                    if not location.a_caution:
                        raise ValueError(_("Indiquez d'abord le montant de la caution."))
                    mode = request.POST.get("caution_mode") or location.caution_mode
                    if mode in dict(Location._meta.get_field("caution_mode").choices):
                        location.caution_mode = mode
                    location.caution_date = timezone.localdate()
                    # Contrôles de la caution seulement (ex. plafond légal des paiements en espèces)
                    from django.core.exceptions import ValidationError
                    try:
                        location.clean()
                    except ValidationError as e:
                        erreurs = getattr(e, "error_dict", {})
                        propres = [m for champ, l in erreurs.items() if champ.startswith("caution")
                                   for err in l for m in err.messages]
                        if propres:
                            raise ValueError(" ".join(propres))
                    location.save(update_fields=["caution_mode", "caution_date", "updated_at"])
                    _log(request.user, ACTION_CAUTION_RECUE, location)
                    messages.success(request, _("Caution de %(m)s € payée aujourd'hui (%(mode)s).") % {
                        "m": f"{location.caution_montant:.2f}", "mode": location.get_caution_mode_display()})
                    return _retour(location, request)

                elif action == "reception":
                    if location.caution_date_cloture:
                        raise ValueError(_("La caution est clôturée : rouvrez-la avant de la modifier."))
                    form_reception = CautionReceptionForm(request.POST, instance=location, prefix="rec")
                    if not form_reception.is_valid():
                        raise ValueError(_erreurs(form_reception))
                    form_reception.save()
                    _log(request.user, ACTION_CAUTION_RECUE, location)
                    messages.success(request, _("Caution enregistrée."))

                elif action == "dommage":
                    form_dommage = DommageLocationForm(request.POST, request.FILES, prefix="dom")
                    if not form_dommage.is_valid():
                        raise ValueError(_erreurs(form_dommage))
                    dommage = form_dommage.save(commit=False)
                    dommage.location = location
                    dommage.save()
                    _log(request.user, ACTION_DOMMAGE, location)
                    messages.success(request, _("Dommage ajouté : %(montant)s € TVAC.") % {"montant": f"{dommage.total_tvac:.2f}"})

                elif action == "materiel":
                    option = get_object_or_404(location.options, pk=request.POST.get("option_id"))
                    enregistrer_retour_materiel(location, option, request.POST.get("etat_retour") or "", request.user,
                                                (request.POST.get("remarque") or "").strip(),
                                                _montant(request.POST.get("montant")))
                    _log(request.user, ACTION_MATERIEL, location)
                    messages.success(request, _("Retour du matériel « %(m)s » enregistré.") % {"m": option.libelle})

                elif action == "materiel_tout_ok":
                    n = 0
                    for option in location.materiel_a_recuperer:
                        enregistrer_retour_materiel(location, option, EtatRetourMateriel.OK, request.user)
                        n += 1
                    _log(request.user, ACTION_MATERIEL, location)
                    messages.success(request, _("%(n)s matériel(s) récupéré(s) en bon état.") % {"n": n})

                elif action == "supprimer_dommage":
                    dommage = get_object_or_404(location.dommages, pk=request.POST.get("dommage_id"))
                    dommage.delete()
                    messages.success(request, _("Dommage supprimé."))

                elif action == "cloturer":
                    if not location.a_caution or not location.caution_date:
                        raise ValueError(_("Enregistrez d'abord la réception de la caution."))
                    form_cloture = CautionClotureForm(request.POST, instance=location, prefix="clo")
                    if not form_cloture.is_valid():
                        raise ValueError(_erreurs(form_cloture))
                    location = form_cloture.save()
                    if location.materiel_a_recuperer:
                        messages.warning(request, _("Matériel prêté pas encore récupéré : %(liste)s.") % {
                            "liste": ", ".join(o.libelle for o in location.materiel_a_recuperer)})
                    non_imputee = synchroniser_retenue_caution(location)
                    _log(request.user, ACTION_CAUTION_CLOTUREE, location)
                    if location.caution_restituee:
                        messages.success(request, _("Caution clôturée : %(rendu)s € à restituer au client (%(mode)s).")
                                         % {"rendu": f"{location.caution_restituee:.2f}",
                                            "mode": location.get_caution_mode_restitution_display()})
                    else:
                        messages.success(request, _("Caution clôturée : entièrement retenue."))
                    if non_imputee:
                        messages.warning(request, _(
                            "%(montant)s € de la retenue ne sont imputés sur aucune facture de dommages émise : "
                            "facturez les dommages puis émettez la facture (la retenue y sera reprise automatiquement)."
                        ) % {"montant": f"{non_imputee:.2f}"})

                elif action == "rouvrir":
                    location.caution_date_cloture = None
                    location.caution_retenue = Decimal("0")
                    location.save(update_fields=["caution_date_cloture", "caution_retenue", "updated_at"])
                    synchroniser_retenue_caution(location)
                    _log(request.user, ACTION_CAUTION_ROUVERTE, location)
                    messages.info(request, _("Caution rouverte : la restitution et la retenue sont annulées."))

                elif action == "facturer":
                    if not _peut_facturer(request.user):
                        raise ValueError(_("Accès refusé"))
                    if request.POST.get("tva_present"):
                        location.dommages_soumis_tva = request.POST.get("dommages_soumis_tva") == "1"
                        location.save(update_fields=["dommages_soumis_tva", "updated_at"])
                    facture, creee, solde = facturer_dommages(location, request.user)
                    if facture is None:
                        if solde < 0:
                            messages.warning(request, _(
                                "Les dommages déjà facturés dépassent le nouveau total (%(montant)s € TVAC) : "
                                "établissez une note de crédit.") % {"montant": f"{-solde:.2f}"})
                        else:
                            messages.info(request, _("Les dommages sont déjà entièrement facturés."))
                        return _retour(location)
                    _log(request.user, ACTION_FACTURE_DOMMAGES, location)
                    messages.success(request, _("Facture des dommages (brouillon) : %(montant)s € TVAC. "
                                                "Vérifiez-la puis émettez-la.") % {"montant": f"{solde:.2f}"})
                    return redirect("facture:modifier", pk=facture.pk)
                else:
                    raise ValueError(_("Action inconnue."))
        except ValueError as e:
            messages.error(request, str(e))
            location.refresh_from_db()
        except Exception as e:  # validation du modèle (plafond espèces, dates…)
            from django.core.exceptions import ValidationError
            if not isinstance(e, ValidationError):
                raise
            messages.error(request, " ".join(e.messages))
            location.refresh_from_db()
        else:
            return _retour(location)

    from facture.models import PaiementFacture
    return render(request, "voiture_location/location_caution.html", {
        "location": location,
        "form_reception": form_reception,
        "form_cloture": form_cloture,
        "form_dommage": form_dommage,
        "peut_facturer": _peut_facturer(request.user),
        "etats_retour": EtatRetourMateriel.choices,
        "factures_dommages": location.factures_dommages,
        "paiements_caution": [p for f in location.factures.all() for p in f.paiements.all() if p.mode == "CAUTION"],
        "soldes": location.soldes_a_regler,
        "blocages_restitution": location.blocages_restitution(location.retenue_proposee),
        "modes_paiement": [(v, l) for v, l in PaiementFacture.Mode.choices if v != PaiementFacture.Mode.CAUTION],
        "aujourdhui": timezone.localdate(),
        "suivi_retour": getattr(location, "agenda_location", None),
    })
