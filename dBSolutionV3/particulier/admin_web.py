"""
Administration web du tenant des particuliers (/tenant/<schéma particuliers>/<langue>/particuliers/) :
statistiques, comptes (activer, désactiver, supprimer) et consultation des données.
Réservée à la direction de ce tenant (et au super admin).
"""
from datetime import timedelta
from functools import wraps

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Max, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from .api.base import ROLE_PARTICULIER, servir_fichier
from .comptes import activer, supprimer_compte
from . import abonnements
from .models import (AbonnementParticulier, AppareilNotification, Depense, Document, Entretien, Formule,
                     JournalAbonnement, Plein, Rappel, Vehicule)


def schema_particuliers():
    return getattr(settings, "PARTICULIERS_SCHEMA", "particuliers")


def admin_particuliers(vue):
    @wraps(vue)
    def enveloppe(request, *args, **kwargs):
        user = request.user
        tenant = getattr(request, "tenant", None)
        autorise = (user.is_superuser or getattr(user, "role", None) == "direction") \
            and getattr(tenant, "schema_name", None) == schema_particuliers()
        if not autorise:
            messages.error(request, _("Accès refusé"))
            return redirect("utilisateurs:dashboard")
        return vue(request, *args, **kwargs)
    return login_required(never_cache(enveloppe))


def _comptes():
    from utilisateurs.models import Utilisateur
    return Utilisateur.objects.filter(role=ROLE_PARTICULIER)


@admin_particuliers
def tableau(request):
    comptes = _comptes()
    il_y_a_30_jours = timezone.now() - timedelta(days=30)
    q = (request.GET.get("q") or "").strip()
    etat = request.GET.get("etat") or ""
    liste = comptes.order_by("-created_at")
    if q:
        liste = liste.filter(Q(email__icontains=q) | Q(nom__icontains=q) | Q(prenom__icontains=q))
    if etat == "actifs":
        liste = liste.filter(is_active=True)
    elif etat == "desactives":
        liste = liste.filter(is_active=False)
    page = Paginator(liste, 50).get_page(request.GET.get("page"))

    # Nombre de véhicules et dernière activité par compte (données du schéma des particuliers)
    ids = [u.pk for u in page]
    par_compte = {r["proprietaire"]: r for r in Vehicule.objects.filter(proprietaire__in=ids)
                  .values("proprietaire").annotate(nb=Count("id"), maj=Max("updated_at"))}
    dernier_plein = dict(Plein.objects.filter(vehicule__proprietaire__in=ids)
                         .values_list("vehicule__proprietaire").annotate(m=Max("created_at")))
    abos = {a.utilisateur_id: a for a in AbonnementParticulier.objects.filter(utilisateur__in=ids)}
    for u in page:
        u.formule = abonnements.formule_effective(u, abos.get(u.pk) or False)
        u.formule_libelle = Formule(u.formule).label
        r = par_compte.get(u.pk, {})
        u.nb_vehicules = r.get("nb", 0)
        u.derniere_activite = max([d for d in (r.get("maj"), dernier_plein.get(u.pk), u.last_login) if d], default=None)

    stats = {
        "comptes": comptes.count(),
        "actifs": comptes.filter(is_active=True).count(),
        "nouveaux_30j": comptes.filter(created_at__gte=il_y_a_30_jours).count(),
        "vehicules": Vehicule.objects.count(),
        "pleins": Plein.objects.count(),
        "pleins_30j": Plein.objects.filter(created_at__gte=il_y_a_30_jours).count(),
        "entretiens": Entretien.objects.count(),
        "documents": Document.objects.count(),
        "rappels_actifs": Rappel.objects.filter(actif=True).count(),
        "formules": _repartition_formules(),
    }
    return render(request, "particulier/admin/tableau.html", {
        "stats": stats, "page": page, "q": q, "etat": etat,
    })


def _repartition_formules():
    """Comptes payants par formule (abonnements en cours)."""
    maintenant = timezone.now()
    en_cours = (AbonnementParticulier.objects.exclude(formule=Formule.GRATUIT)
                .filter(Q(date_fin__isnull=True) | Q(date_fin__gt=maintenant)))
    par = dict(en_cours.values_list("formule").annotate(n=Count("id")))
    return [(Formule(f).label, par.get(f, 0)) for f in (Formule.BRONZE, Formule.SILVER, Formule.GOLD)]


@admin_particuliers
def compte(request, pk):
    user = get_object_or_404(_comptes(), pk=pk)
    vehicules = (Vehicule.objects.filter(proprietaire=user)
                 .annotate(nb_pleins=Count("pleins", distinct=True), nb_entretiens=Count("entretiens", distinct=True),
                           nb_documents=Count("documents", distinct=True), nb_rappels=Count("rappels", distinct=True))
                 .order_by("archive", "marque"))
    documents = Document.objects.filter(vehicule__proprietaire=user).select_related("vehicule").order_by("-created_at")[:20]
    pleins = Plein.objects.filter(vehicule__proprietaire=user).select_related("vehicule").order_by("-date")[:20]
    return render(request, "particulier/admin/compte.html", {
        "compte": user, "vehicules": vehicules, "documents": documents, "pleins": pleins,
        "nb_depenses": Depense.objects.filter(vehicule__proprietaire=user).count(),
        "abonnement": abonnements.abonnement(user),
        "etat_abonnement": abonnements.etat(user),
        "formules": [(f.value, f.label, abonnements.LIMITES[f]) for f in abonnements.ORDRE],
        "mode_achats": abonnements.mode_achats(),
        "journal": JournalAbonnement.objects.filter(utilisateur=user)[:20],
        "appareils": AppareilNotification.objects.filter(utilisateur=user).count(),
    })


@admin_particuliers
@require_POST
def compte_formule(request, pk):
    """Attribution d'une formule par l'administration (offerte, support, tests)."""
    from datetime import datetime, time
    user = get_object_or_404(_comptes(), pk=pk)
    formule = request.POST.get("formule")
    if formule not in abonnements.LIMITES:
        messages.error(request, _("Formule inconnue."))
        return redirect("particulier_admin:compte", pk=pk)
    date_fin = None
    if request.POST.get("date_fin"):
        try:
            jour = datetime.strptime(request.POST["date_fin"], "%Y-%m-%d").date()
        except ValueError:
            messages.error(request, _("Date de fin invalide."))
            return redirect("particulier_admin:compte", pk=pk)
        date_fin = timezone.make_aware(datetime.combine(jour, time(23, 59, 59)))
    abonnements.attribuer(user, formule, date_fin, note=(request.POST.get("note") or "").strip()[:255])
    messages.success(request, _("Formule %(f)s attribuée.") % {"f": Formule(formule).label})
    return redirect("particulier_admin:compte", pk=pk)


@admin_particuliers
@require_POST
def compte_activer(request, pk):
    user = get_object_or_404(_comptes(), pk=pk)
    actif = request.POST.get("actif") == "1"
    activer(user, actif)
    messages.success(request, _("Compte réactivé.") if actif else _("Compte désactivé : l'utilisateur est déconnecté de l'application."))
    return redirect("particulier_admin:compte", pk=pk)


@admin_particuliers
@require_POST
def compte_supprimer(request, pk):
    user = get_object_or_404(_comptes(), pk=pk)
    if request.POST.get("confirmation", "").strip().lower() != (user.email or "").lower():
        messages.error(request, _("Recopiez l'adresse email du compte pour confirmer la suppression."))
        return redirect("particulier_admin:compte", pk=pk)
    email = user.email
    supprimer_compte(user)
    messages.success(request, _("Le compte %(email)s et toutes ses données ont été supprimés.") % {"email": email})
    return redirect("particulier_admin:tableau")


FICHIERS = {
    ("plein", "ticket"): Plein,
    ("entretien", "facture"): Entretien,
    ("document", "fichier"): Document,
    ("vehicule", "photo"): Vehicule,
}


@admin_particuliers
def fichier(request, modele, pk, champ):
    """Fichier privé d'un particulier (jamais servi par /media/)."""
    classe = FICHIERS.get((modele, champ))
    if classe is None:
        raise Http404
    return servir_fichier(getattr(get_object_or_404(classe, pk=pk), champ))


# ==================================================================
# MONITORING DU SERVEUR (vue « particuliers » : serveur + trafic de l'application)
# ==================================================================
@admin_particuliers
def monitoring(request):
    from django_tenants.utils import get_public_schema_name, schema_context
    from monitoring import activite
    from monitoring.systeme import etat_serveur, taille_media
    from monitoring.views import _alertes, _migration_manquante, _tables_pretes
    from societe.models import Societe

    if not _tables_pretes():
        return _migration_manquante(request)
    schema = schema_particuliers()
    with schema_context(get_public_schema_name()):
        societe = Societe.objects.get(schema_name=schema)
    p = activite.periode(request.GET.get("periode"))
    maintenant = timezone.now()
    etat = etat_serveur()
    base = activite.stats_base()
    cx = activite.connexions()

    tous = activite.trafic_par_schema(p["debut"])
    total_global = activite.total_trafic(tous)
    total_1h = activite.total_trafic(activite.trafic_par_schema(maintenant - timedelta(hours=1)))
    vide = activite._finaliser(activite._vide())
    tr = tous.get(schema) or vide
    resume = {
        "1h": activite.trafic_par_schema(maintenant - timedelta(hours=1), schema).get(schema) or vide,
        "24h": activite.trafic_par_schema(maintenant - timedelta(hours=24), schema).get(schema) or vide,
        "7j": activite.trafic_par_schema(maintenant - timedelta(days=7), schema).get(schema) or vide,
    }
    serveur = activite.serie_serveur(p, schema=schema)
    return render(request, "particulier/admin/monitoring.html", {
        "societe": societe, "schema": schema,
        "periode": p, "periodes": activite.PERIODES,
        "etat": etat, "base": base, "media": taille_media(), "cx": cx,
        "alertes": _alertes(etat, base, total_1h),
        "total": total_global, "total_1h": total_1h,
        "trafic": tr, "resume": resume,
        "part_charge": round(100.0 * (tr["duree_ms_total"] or 0) / total_global["duree_ms_total"], 1)
        if total_global["duree_ms_total"] else 0,
        "part_requetes": round(100.0 * (tr["requetes"] or 0) / total_global["requetes"], 1)
        if total_global["requetes"] else 0,
        "db": base["schemas"].get(schema),
        "comptes_actifs_24h": _comptes().filter(last_login__gte=maintenant - timedelta(hours=24)).count(),
        "graphiques": {"serveur": serveur, "trafic": activite.serie_trafic(p, schema=schema)},
        "en_ligne_minutes": activite.EN_LIGNE_MINUTES,
    })


@admin_particuliers
def monitoring_api(request):
    from django.http import JsonResponse
    from monitoring.views import donnees_api
    return JsonResponse(donnees_api(request))


# ==================================================================
# ABONNEMENTS ET NOTIFICATIONS (monitoring) : réglages, actions, e-mails
# ==================================================================
def _fichier_ok(chemin):
    import os
    return bool(chemin) and os.path.isfile(chemin)


def _reglages(request):
    """Réglages lus dans settings / .env (aucun secret affiché)."""
    s = settings
    backend = getattr(s, "EMAIL_BACKEND", "")
    smtp = "smtp" in backend
    url = request.build_absolute_uri
    rtdn = getattr(s, "GOOGLE_RTDN_JETON", "")
    return [
        (_("Achats intégrés"), [
            (_("Mode"), abonnements.mode_achats(), abonnements.mode_achats() == "store" or settings.DEBUG,
             _("« store » en production : seules les preuves vérifiées par Apple / Google sont acceptées.")),
            (_("Achats Sandbox acceptés"), _("oui") if abonnements.sandbox_accepte() else _("non"), None, ""),
            (_("Produits"), ", ".join(f"{p} → {f}" for p, f in abonnements.produits().items()), None, ""),
        ]),
        (_("App Store (Apple)"), [
            (_("Bundle ID"), getattr(s, "APPLE_BUNDLE_ID", "") or "—", bool(getattr(s, "APPLE_BUNDLE_ID", "")), ""),
            (_("Certificat Apple Root CA G3"), getattr(s, "APPLE_ROOT_CA_G3", "") or _("non défini"),
             _fichier_ok(getattr(s, "APPLE_ROOT_CA_G3", "")), _("Nécessaire pour vérifier les achats et notifications.")),
            (_("URL des notifications (V2)"), url("/api/v1/abonnement/notifications/apple/"), None,
             _("À saisir dans App Store Connect → App → Informations sur l'app.")),
        ]),
        (_("Google Play"), [
            (_("Package"), getattr(s, "GOOGLE_PACKAGE_NAME", "") or "—", bool(getattr(s, "GOOGLE_PACKAGE_NAME", "")), ""),
            (_("Compte de service (JSON)"), getattr(s, "GOOGLE_SERVICE_ACCOUNT_FILE", "") or _("non défini"),
             _fichier_ok(getattr(s, "GOOGLE_SERVICE_ACCOUNT_FILE", "")), ""),
            (_("Jeton des notifications (RTDN)"), _("défini") if rtdn else _("non défini"), bool(rtdn), ""),
            (_("URL des notifications (Pub/Sub push)"),
             url("/api/v1/abonnement/notifications/google/") + "?jeton=…", None,
             _("Abonnement push du sujet Pub/Sub, avec le jeton GOOGLE_RTDN_JETON.")),
        ]),
        (_("E-mail"), [
            (_("Service"), "Brevo (API)" if "brevo" in backend else ("SMTP" if smtp else _("console (pas d'envoi)")),
             "console" not in backend, backend),
            (_("Serveur SMTP"), f"{s.EMAIL_HOST}:{s.EMAIL_PORT}" if smtp and s.EMAIL_HOST else "—",
             bool(s.EMAIL_HOST) if smtp else None, _("TLS") if getattr(s, "EMAIL_USE_TLS", False) else ""),
            (_("Identifiant"), getattr(s, "EMAIL_HOST_USER", "") or "—", None, ""),
            (_("Mot de passe / clé"), _("défini") if (s.EMAIL_HOST_PASSWORD or getattr(s, "BREVO_API_KEY", ""))
             else _("non défini"), bool(s.EMAIL_HOST_PASSWORD or getattr(s, "BREVO_API_KEY", "")), ""),
            (_("Expéditeur"), s.DEFAULT_FROM_EMAIL, bool(s.DEFAULT_FROM_EMAIL), ""),
        ]),
        (_("Notifications push (Firebase)"), [
            (_("Compte de service (JSON)"), getattr(s, "FIREBASE_SERVICE_ACCOUNT_FILE", "") or _("non défini"),
             _fichier_ok(getattr(s, "FIREBASE_SERVICE_ACCOUNT_FILE", "")), _("Vide : pas de notifications push.")),
            (_("Projet"), getattr(s, "FIREBASE_PROJECT_ID", "") or _("lu dans la clé JSON"), None, ""),
        ]),
    ]


@admin_particuliers
def abonnements_monitoring(request):
    from .models import (AppareilNotification, CategorieJournal, JournalAbonnement, NotificationAbonnement,
                         StatutPaiement)
    maintenant = timezone.now()
    payants = AbonnementParticulier.objects.exclude(formule=Formule.GRATUIT).select_related("utilisateur")
    actifs = [a for a in payants if abonnements.formule_effective(a.utilisateur, a, maintenant) != Formule.GRATUIT]
    grace = [a for a in payants if a.statut_paiement == StatutPaiement.GRACE]
    echec = [a for a in payants if a.statut_paiement == StatutPaiement.ECHEC]
    renouvellements = sorted((a for a in actifs if a.renouvellement_auto and a.date_fin
                              and a.date_fin <= maintenant + timedelta(days=30)), key=lambda a: a.date_fin)
    derniere_tache = JournalAbonnement.objects.filter(categorie="tache").first()

    journal = JournalAbonnement.objects.select_related("utilisateur")
    categorie = request.GET.get("categorie") or ""
    if categorie:
        journal = journal.filter(categorie=categorie)
    q = (request.GET.get("q") or "").strip()
    if q:
        journal = journal.filter(Q(destinataire__icontains=q) | Q(utilisateur__email__icontains=q)
                                 | Q(type__icontains=q) | Q(message__icontains=q))
    if request.GET.get("erreurs") == "1":
        journal = journal.filter(succes=False)
    page = Paginator(journal, 50).get_page(request.GET.get("page"))

    il_y_a_30j = maintenant - timedelta(days=30)
    emails = JournalAbonnement.objects.filter(categorie="email", date__gte=il_y_a_30j)
    return render(request, "particulier/admin/abonnements.html", {
        "stats": {
            "actifs": len(actifs), "grace": len(grace), "echec": len(echec),
            "renouvellements_7j": sum(1 for a in renouvellements if a.date_fin <= maintenant + timedelta(days=7)),
            "notifications_30j": NotificationAbonnement.objects.filter(envoyee_le__gte=il_y_a_30j).count(),
            "emails_30j": emails.filter(succes=True).count(),
            "emails_erreurs_30j": emails.filter(succes=False).count(),
            "appareils": dict(AppareilNotification.objects.values_list("plateforme").annotate(n=Count("id"))),
        },
        "a_surveiller": grace + echec,
        "renouvellements": renouvellements[:20],
        "derniere_tache": derniere_tache,
        "tache_en_retard": not derniere_tache or derniere_tache.date < maintenant - timedelta(hours=26),
        "reglages": _reglages(request),
        "page": page, "categories": CategorieJournal.choices, "categorie": categorie, "q": q,
        "erreurs": request.GET.get("erreurs") == "1",
    })


@admin_particuliers
@require_POST
def abonnements_email_test(request):
    """E-mail de test à l'adresse saisie (par défaut : celle de l'administrateur connecté)."""
    from django.core.mail import send_mail
    from .journal import noter
    destinataire = (request.POST.get("email") or request.user.email or "").strip()
    if not destinataire:
        messages.error(request, _("Aucune adresse e-mail."))
        return redirect("particulier_admin:abonnements")
    sujet = _("CarsCosts : e-mail de test")
    try:
        send_mail(sujet, _("Cet e-mail de test confirme que l'envoi fonctionne (%(backend)s).")
                  % {"backend": settings.EMAIL_BACKEND}, None, [destinataire])
    except Exception as e:
        noter("email", "test", None, sujet, False, destinataire=destinataire, erreur=str(e)[:500],
              par=request.user.email)
        messages.error(request, _("Échec de l'envoi : %s") % e)
    else:
        noter("email", "test", None, sujet, True, destinataire=destinataire, par=request.user.email)
        messages.success(request, _("E-mail de test envoyé à %s.") % destinataire)
    return redirect("particulier_admin:abonnements")


@admin_particuliers
@require_POST
def abonnements_lancer(request):
    """Lance tout de suite la tâche quotidienne des rappels (comme le cron)."""
    from .notifications import tache_quotidienne
    n = tache_quotidienne(origine=_("manuel (%s)") % request.user.email)
    messages.success(request, _("Rappels traités : %d notification(s) envoyée(s).") % n)
    return redirect("particulier_admin:abonnements")


@admin_particuliers
def tarifs(request):
    """Prix affichés des formules Bronze / Silver / Gold (mensuel et annuel)."""
    from decimal import Decimal, InvalidOperation
    from .models import TarifFormule
    actuels = abonnements.tarifs()
    formules = [f for f in abonnements.ORDRE if f != Formule.GRATUIT]
    erreurs = []
    if request.method == "POST":
        devise = (request.POST.get("devise") or "EUR").strip().upper()[:3] or "EUR"
        valeurs = {}
        for f in formules:
            try:
                m = Decimal((request.POST.get(f"{f}_mensuel") or "").replace(",", ".").strip())
                a = Decimal((request.POST.get(f"{f}_annuel") or "").replace(",", ".").strip())
                if m < 0 or a < 0:
                    raise InvalidOperation
                valeurs[f] = (m.quantize(Decimal("0.01")), a.quantize(Decimal("0.01")))
            except (InvalidOperation, ValueError):
                erreurs.append(Formule(f).label)
        if not erreurs:
            for f, (m, a) in valeurs.items():
                TarifFormule.objects.update_or_create(formule=f, defaults={"prix_mensuel": m, "prix_annuel": a,
                                                                           "devise": devise})
            messages.success(request, _("Tarifs enregistrés. Reportez les mêmes prix dans App Store Connect et "
                                        "la Google Play Console : c'est le prix des stores qui est facturé."))
            return redirect("particulier_admin:tarifs")
        messages.error(request, _("Prix invalide pour : %(formules)s.") % {"formules": ", ".join(erreurs)})
    lignes = [{"code": f, "libelle": Formule(f).label, "limite": abonnements.LIMITES[f],
               "mensuel": request.POST.get(f"{f}_mensuel", actuels[f]["mensuel"]),
               "annuel": request.POST.get(f"{f}_annuel", actuels[f]["annuel"])} for f in formules]
    return render(request, "particulier/admin/tarifs.html", {
        "lignes": lignes, "devise": actuels[formules[0]]["devise"], "au_dela": abonnements.au_dela(),
        "produits": abonnements.produits()})



# ==================================================================
# Facturation par les stores : licences, transactions, TVA, commission, versements, rapports
# ==================================================================
def _periode_facturation(request):
    from datetime import date
    aujourd_hui = timezone.localdate()
    try:
        annee = int(request.GET.get("annee") or aujourd_hui.year)
    except ValueError:
        annee = aujourd_hui.year
    try:
        mois = int(request.GET.get("mois") or 0)
    except ValueError:
        mois = 0
    if 1 <= mois <= 12:
        debut = date(annee, mois, 1)
        fin = date(annee + (mois == 12), mois % 12 + 1, 1) - timedelta(days=1)
    else:
        mois, debut, fin = 0, date(annee, 1, 1), date(annee, 12, 31)
    return annee, mois, debut, fin


@admin_particuliers
def facturation(request):
    import csv
    from django.http import HttpResponse
    from . import facturation as fac
    from .models import (Formule as F, PeriodeFacturation, ReglagesStores, SourceAbonnement, StatutTransaction,
                         TypeTransaction, VersementStore)
    annee, mois, debut, fin = _periode_facturation(request)
    plateforme = request.GET.get("plateforme") or ""
    tests = request.GET.get("tests") == "1"
    statut = request.GET.get("statut") or ""
    qs = fac.transactions(debut, fin, plateforme, tests)

    if request.GET.get("export") == "csv":
        reponse = HttpResponse(content_type="text/csv; charset=utf-8")
        reponse["Content-Disposition"] = f'attachment; filename="facturation_particuliers_{debut:%Y%m%d}_{fin:%Y%m%d}.csv"'
        reponse.write("﻿")
        w = csv.writer(reponse, delimiter=";")
        w.writerow([_("Date"), _("Plateforme"), _("Type"), _("Compte"), _("Formule"), _("Période"), _("Pays"),
                    _("Devise"), _("TVAC"), _("Taux TVA"), _("TVA"), _("HTVA"), _("Taux commission"), _("Commission"),
                    _("Net"), _("Statut"), _("Versement"), _("Montant estimé"), _("Référence")])
        n2 = lambda x: f"{x:.2f}".replace(".", ",") if x is not None else ""  # noqa: E731
        for t in qs.order_by("date"):
            w.writerow([f"{timezone.localtime(t.date):%d/%m/%Y %H:%M}", t.get_plateforme_display(), t.get_type_display(),
                        t.utilisateur.email if t.utilisateur else "", t.get_formule_display(), t.get_periode_display(),
                        t.pays, t.devise, n2(t.montant_ttc), n2(t.taux_tva), n2(t.montant_tva), n2(t.montant_ht),
                        n2(t.taux_commission), n2(t.commission), n2(t.net), t.get_statut_display(),
                        f"{t.versement.date_versement:%d/%m/%Y}" if t.versement else "",
                        _("oui") if t.montant_estime else "", t.reference_transaction])
        return reponse

    liste = qs.filter(statut=statut) if statut else qs
    page = Paginator(liste, 50).get_page(request.GET.get("page"))
    plateformes = dict(SourceAbonnement.choices)
    noms_mois = [(i, _(n)) for i, n in enumerate(["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
                                                    "août", "septembre", "octobre", "novembre", "décembre"], 1)]
    return render(request, "particulier/admin/facturation.html", {
        "annee": annee, "mois": mois, "debut": debut, "fin": fin, "plateforme": plateforme, "tests": tests,
        "statut": statut, "annees": range(timezone.localdate().year - 4, timezone.localdate().year + 1),
        "noms_mois": noms_mois, "plateformes": [(SourceAbonnement.APPLE, plateformes[SourceAbonnement.APPLE]),
                                                (SourceAbonnement.GOOGLE, plateformes[SourceAbonnement.GOOGLE]),
                                                (SourceAbonnement.TEST, plateformes[SourceAbonnement.TEST])],
        "statuts": StatutTransaction.choices,
        "licences": fac.licences(),
        "totaux": fac.totaux(qs),
        "par_plateforme": fac.ventilation(qs, "plateforme", plateformes),
        "par_formule": fac.ventilation(qs, "formule", dict(F.choices)),
        "par_periode": fac.ventilation(qs, "periode", dict(PeriodeFacturation.choices)),
        "par_type": fac.ventilation(qs, "type", dict(TypeTransaction.choices)),
        "par_pays": fac.ventilation(qs, "pays"),
        "par_mois": [dict(r, nom=dict(noms_mois).get(r["mois"])) for r in fac.par_mois(qs, annee)] if not mois else [],
        "page": page,
        "versements": VersementStore.objects.filter(periode_fin__gte=debut, periode_debut__lte=fin)
                       .annotate(nb=Count("transactions")),
        "reglages": ReglagesStores.actuels(),
    })


@admin_particuliers
@require_POST
def facturation_versement(request):
    """Ajoute un versement d'un store et marque « versées » les transactions de sa période."""
    from datetime import date
    from decimal import Decimal, InvalidOperation
    from . import facturation as fac
    from .models import SourceAbonnement, VersementStore
    p = request.POST
    try:
        plateforme = p.get("plateforme")
        if plateforme not in (SourceAbonnement.APPLE, SourceAbonnement.GOOGLE):
            raise ValueError
        v = VersementStore.objects.create(
            plateforme=plateforme, date_versement=date.fromisoformat(p.get("date_versement")),
            periode_debut=date.fromisoformat(p.get("periode_debut")), periode_fin=date.fromisoformat(p.get("periode_fin")),
            montant=Decimal((p.get("montant") or "").replace(",", ".")), devise=(p.get("devise") or "EUR").upper()[:3],
            reference=(p.get("reference") or "")[:120], note=(p.get("note") or "")[:255])
    except (ValueError, TypeError, InvalidOperation):
        messages.error(request, _("Versement invalide : vérifiez la plateforme, les dates et le montant."))
        return redirect(request.META.get("HTTP_REFERER") or "particulier_admin:facturation")
    n = fac.appliquer_versement(v)
    from .journal import noter
    noter("admin", "versement", None, _("Versement %(p)s du %(d)s : %(m)s %(dev)s, %(n)s transaction(s) rapprochée(s).") % {
        "p": v.get_plateforme_display(), "d": v.date_versement.strftime("%d/%m/%Y"), "m": v.montant, "dev": v.devise,
        "n": n}, par=request.user.email)
    messages.success(request, _("Versement enregistré : %(n)s transaction(s) marquée(s) « versée ».") % {"n": n})
    return redirect(request.META.get("HTTP_REFERER") or "particulier_admin:facturation")


@admin_particuliers
@require_POST
def facturation_versement_supprimer(request, pk):
    from . import facturation as fac
    from .models import VersementStore
    v = get_object_or_404(VersementStore, pk=pk)
    fac.annuler_versement(v)
    v.delete()
    messages.success(request, _("Versement supprimé : ses transactions sont de nouveau « versement attendu »."))
    return redirect(request.META.get("HTTP_REFERER") or "particulier_admin:facturation")


@admin_particuliers
@require_POST
def facturation_reglages(request):
    """Taux de commission des stores."""
    from datetime import date
    from decimal import Decimal, InvalidOperation
    from .models import ReglagesStores
    r = ReglagesStores.objects.first() or ReglagesStores.actuels()
    p = request.POST
    try:
        r.apple_petite_entreprise = p.get("apple_petite_entreprise") == "on"
        for champ in ("apple_taux_standard", "apple_taux_ue", "apple_taux_reduit", "google_taux"):
            v = Decimal((p.get(champ) or "").replace(",", "."))
            if not (0 <= v <= 100):
                raise InvalidOperation
            setattr(r, champ, v)
        r.apple_date_ue = date.fromisoformat(p["apple_date_ue"]) if p.get("apple_date_ue") else None
        r.save()
    except (ValueError, InvalidOperation):
        messages.error(request, _("Taux invalide."))
    else:
        messages.success(request, _("Taux de commission enregistrés (appliqués aux nouvelles transactions)."))
    return redirect(request.META.get("HTTP_REFERER") or "particulier_admin:facturation")


# ==================================================================
# STATISTIQUES DE L'APPLICATION
# ==================================================================
@admin_particuliers
def statistiques(request):
    from . import statistiques as st
    try:
        nb_mois = int(request.GET.get("mois") or 12)
    except ValueError:
        nb_mois = 12
    if nb_mois not in st.PERIODES_MOIS:
        nb_mois = 12
    stats = st.calculer(nb_mois)
    if request.GET.get("export") == "csv":
        import csv
        from django.http import HttpResponse
        reponse = HttpResponse(content_type="text/csv; charset=utf-8")
        reponse["Content-Disposition"] = f'attachment; filename="statistiques_carscosts_{timezone.now():%Y%m%d}.csv"'
        reponse.write("\ufeff")
        ecrivain = csv.writer(reponse, delimiter=";")
        for ligne in st.lignes_csv(stats):
            ecrivain.writerow(ligne)
        return reponse
    return render(request, "particulier/admin/statistiques.html", {"s": stats, "graphiques": st.graphiques(stats)})
