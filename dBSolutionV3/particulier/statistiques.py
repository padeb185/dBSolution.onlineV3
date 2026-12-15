# -*- coding: utf-8 -*-
"""
Statistiques de l'application CarsCosts (tenant des particuliers) pour l'administration :
croissance des comptes, utilisateurs actifs, rétention, formules et conversion, plateformes, langues et pays,
parc de véhicules, utilisation des fonctions et activité mensuelle.

« Actif » sur une période : connexion (last_login) ou saisie de données (plein, relevé, entretien, dépense,
document, maintenance) pendant la période.
"""
from collections import Counter
from datetime import timedelta

from django.conf import settings
from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.utils import timezone
from django.utils.translation import gettext as _

from . import abonnements
from .api.base import ROLE_PARTICULIER
from .models import (AbonnementParticulier, AppareilNotification, CarteCarburantParticulier, Depense, Document,
                     Entretien, Financement, Formule, LocationParticulier, MaintenanceParticulier, PeriodeFacturation,
                     Plein, PreferencesParticulier, ProfilFiscal, Rappel, ReleveKilometrique, RevenuVTC,
                     SourceAbonnement, TrainPneus, Vehicule, VenteParticulier)

PERIODES_MOIS = (6, 12, 24, 36)

# Saisies qui comptent comme activité (modèle, libellé)
SAISIES = (
    (Plein, "Pleins et recharges"),
    (ReleveKilometrique, "Relevés kilométriques"),
    (Entretien, "Entretiens"),
    (MaintenanceParticulier, "Interventions (factures garage)"),
    (Depense, "Dépenses"),
    (Document, "Documents"),
)

# Fonctions de l'application : (modèle, libellé, chemin vers le propriétaire)
FONCTIONS = (
    (Plein, "Pleins et recharges", "vehicule__proprietaire"),
    (ReleveKilometrique, "Relevés kilométriques", "vehicule__proprietaire"),
    (Entretien, "Entretiens", "vehicule__proprietaire"),
    (MaintenanceParticulier, "Interventions (factures garage)", "vehicule__proprietaire"),
    (Depense, "Dépenses", "vehicule__proprietaire"),
    (Document, "Documents", "vehicule__proprietaire"),
    (Rappel, "Rappels", "vehicule__proprietaire"),
    (TrainPneus, "Pneus", "vehicule__proprietaire"),
    (CarteCarburantParticulier, "Cartes carburant", "proprietaire"),
    (Financement, "Financements", "vehicule__proprietaire"),
    (ProfilFiscal, "Profils fiscaux (déductibilité)", "vehicule__proprietaire"),
    (VenteParticulier, "Ventes de véhicules", "vehicule__proprietaire"),
    (LocationParticulier, "Locations", "vehicule__proprietaire"),
    (RevenuVTC, "VTC / taxi", "vehicule__proprietaire"),
)


def comptes():
    from utilisateurs.models import Utilisateur
    return Utilisateur.objects.filter(role=ROLE_PARTICULIER)


def _pct(n, d):
    return round(100.0 * n / d, 1) if d else 0.0


def actifs_depuis(depuis, jusqua=None):
    """Identifiants des comptes actifs entre les deux dates (connexion ou saisie)."""
    qs = comptes().filter(last_login__gte=depuis)
    if jusqua:
        qs = qs.filter(last_login__lt=jusqua)
    ids = set(qs.values_list("pk", flat=True))
    for modele, _libelle in SAISIES:
        q = modele.objects.filter(created_at__gte=depuis)
        if jusqua:
            q = q.filter(created_at__lt=jusqua)
        ids.update(q.values_list("vehicule__proprietaire", flat=True).distinct())
    ids.discard(None)
    return ids


def mois_glissants(nb, maintenant=None):
    """Premiers jours des nb derniers mois (du plus ancien au mois courant)."""
    maintenant = maintenant or timezone.now()
    a, m = maintenant.year, maintenant.month
    liste = []
    for _i in range(nb):
        liste.append((a, m))
        m -= 1
        if m == 0:
            a, m = a - 1, 12
    return list(reversed(liste))


def _par_mois(qs, champ, debut):
    rows = (qs.filter(**{f"{champ}__gte": debut}).annotate(mois=TruncMonth(champ))
            .values("mois").annotate(n=Count("pk")))
    return {(r["mois"].year, r["mois"].month): r["n"] for r in rows if r["mois"]}


def _repartition(paires, libelles=None, top=None):
    """[(clé, n)] → [{"cle", "libelle", "n", "pct"}] trié par effectif décroissant."""
    total = sum(n for _c, n in paires) or 0
    lignes = sorted(((c, n) for c, n in paires if n), key=lambda x: (-x[1], str(x[0])))
    if top and len(lignes) > top:
        autres = sum(n for _c, n in lignes[top:])
        lignes = lignes[:top] + [("…", autres)]
    return [{"cle": c, "libelle": (libelles or {}).get(c, c or _("Non renseigné")), "n": n, "pct": _pct(n, total)}
            for c, n in lignes]


def calculer(nb_mois=12, maintenant=None):
    maintenant = maintenant or timezone.now()
    tous = comptes()
    nb_comptes = tous.count()
    nb_actives = tous.filter(is_active=True).count()
    mois = mois_glissants(nb_mois, maintenant)
    debut = maintenant.replace(year=mois[0][0], month=mois[0][1], day=1, hour=0, minute=0, second=0, microsecond=0)

    # ---------------------------------------------------------------- utilisateurs actifs
    a1 = actifs_depuis(maintenant - timedelta(days=1))
    a7 = actifs_depuis(maintenant - timedelta(days=7))
    a30 = actifs_depuis(maintenant - timedelta(days=30))
    anciens = set(tous.filter(created_at__lte=maintenant - timedelta(days=30)).values_list("pk", flat=True))
    retention_30 = _pct(len(anciens & a30), len(anciens))
    anciens_90 = set(tous.filter(created_at__lte=maintenant - timedelta(days=90)).values_list("pk", flat=True))
    retention_90 = _pct(len(anciens_90 & a30), len(anciens_90))

    # ---------------------------------------------------------------- inscriptions et activité par mois
    inscrits = _par_mois(tous, "created_at", debut)
    avant = tous.filter(created_at__lt=debut).count()
    saisies_mois = {libelle: _par_mois(modele.objects.all(), "created_at", debut) for modele, libelle in SAISIES}
    serie, cumul = [], avant
    for a, m in mois:
        n = inscrits.get((a, m), 0)
        cumul += n
        serie.append({"mois": f"{m:02d}/{a}", "inscriptions": n, "cumul": cumul,
                      "saisies": {lib: saisies_mois[lib].get((a, m), 0) for _mod, lib in SAISIES}})
    # Comptes actifs par mois (connexion ou saisie dans le mois). last_login ne garde que la dernière connexion :
    # pour les mois passés, seules les saisies et les dernières connexions tombant dans le mois sont comptées.
    for ligne, (a, m) in zip(serie, mois):
        d = maintenant.replace(year=a, month=m, day=1, hour=0, minute=0, second=0, microsecond=0)
        f = (d + timedelta(days=32)).replace(day=1)
        ligne["actifs"] = len(actifs_depuis(d, f))

    # ---------------------------------------------------------------- formules, conversion, stores
    abos = {a.utilisateur_id: a for a in AbonnementParticulier.objects.all()}
    effectives = Counter()
    for uid in tous.filter(is_active=True).values_list("pk", flat=True):
        effectives[abonnements.formule_effective(None, abos.get(uid) or False, maintenant)] += 1
    payants = sum(n for f, n in effectives.items() if f != Formule.GRATUIT)
    en_cours = [a for a in abos.values() if abonnements.formule_effective(None, a, maintenant) != Formule.GRATUIT]
    libelles_formules = dict(Formule.choices)
    formules = [{"cle": f, "libelle": libelles_formules[f], "n": effectives.get(f, 0),
                 "pct": _pct(effectives.get(f, 0), nb_actives)}
                for f in (Formule.GRATUIT, Formule.BRONZE, Formule.SILVER, Formule.GOLD)]
    sources = _repartition(Counter(a.source for a in en_cours).items(), dict(SourceAbonnement.choices))
    periodes = _repartition(Counter(a.periode for a in en_cours).items(), dict(PeriodeFacturation.choices))
    en_grace = sum(1 for a in en_cours if a.statut_paiement == "grace")
    renouvellement_coupe = sum(1 for a in en_cours if a.source in ("apple", "google") and not a.renouvellement_auto)

    # ---------------------------------------------------------------- appareils, langues, pays
    par_plateforme = Counter()
    for uid, plat in AppareilNotification.objects.values_list("utilisateur", "plateforme").distinct():
        par_plateforme[(plat or "").lower()] += 1
    plateformes = _repartition(par_plateforme.items(), {"ios": "iPhone / iPad", "android": "Android",
                                                      "macos": "Mac", "windows": "Windows", "web": "Web"})
    prefs = PreferencesParticulier.objects.filter(utilisateur__in=tous)
    langues = _repartition(list(prefs.values_list("langue").annotate(n=Count("pk"))),
                           {code: nom for code, nom in settings.LANGUAGES})
    pays = _repartition(list(prefs.values_list("pays_defaut").annotate(n=Count("pk"))), top=15)

    # ---------------------------------------------------------------- véhicules
    vehicules = Vehicule.objects.filter(proprietaire__in=tous)
    nb_vehicules = vehicules.count()
    actifs_v = vehicules.filter(archive=False)
    par_compte = Counter(actifs_v.values_list("proprietaire", flat=True))
    tranches = Counter()
    for _uid, n in par_compte.items():
        tranches["1" if n == 1 else "2" if n == 2 else "3–5" if n <= 5 else "6–10" if n <= 10 else "> 10"] += 1
    tranches["0"] = max(nb_comptes - len(par_compte), 0)
    ordre_tranches = ["0", "1", "2", "3–5", "6–10", "> 10"]
    repart_vehicules = [{"libelle": t, "n": tranches.get(t, 0), "pct": _pct(tranches.get(t, 0), nb_comptes)}
                        for t in ordre_tranches]
    energies = _repartition(list(actifs_v.values_list("energie").annotate(n=Count("pk"))),
                            dict(Vehicule._meta.get_field("energie").choices))
    types = _repartition(list(actifs_v.values_list("type_vehicule").annotate(n=Count("pk"))),
                         dict(Vehicule._meta.get_field("type_vehicule").choices))
    marques = Counter()
    for m in actifs_v.values_list("marque", flat=True):
        marques[(m or "").strip().title()] += 1
    top_marques = _repartition(marques.items(), top=15)

    # ---------------------------------------------------------------- fonctions utilisées
    il_y_a_30 = maintenant - timedelta(days=30)
    fonctions = []
    for modele, libelle, chemin in FONCTIONS:
        qs = modele.objects.filter(**{f"{chemin}__in": tous})
        utilisateurs = qs.values(chemin).distinct().count()
        champ_date = "created_at" if any(f.name == "created_at" for f in modele._meta.get_fields()) else None
        fonctions.append({
            "libelle": libelle, "enregistrements": qs.count(), "comptes": utilisateurs,
            "pct": _pct(utilisateurs, nb_comptes),
            "recents": qs.filter(created_at__gte=il_y_a_30).count() if champ_date else None,
        })
    fonctions.sort(key=lambda f: -f["comptes"])

    return {
        "maintenant": maintenant, "nb_mois": nb_mois, "periodes_mois": PERIODES_MOIS,
        "kpi": {
            "comptes": nb_comptes, "actives": nb_actives, "desactives": nb_comptes - nb_actives,
            "nouveaux_7j": tous.filter(created_at__gte=maintenant - timedelta(days=7)).count(),
            "nouveaux_30j": tous.filter(created_at__gte=il_y_a_30).count(),
            "dau": len(a1), "wau": len(a7), "mau": len(a30),
            "stickiness": _pct(len(a1), len(a30)),
            "retention_30": retention_30, "retention_90": retention_90,
            "payants": payants, "conversion": _pct(payants, nb_actives),
            "en_grace": en_grace, "renouvellement_coupe": renouvellement_coupe,
            "vehicules": nb_vehicules, "vehicules_actifs": actifs_v.count(),
            "vehicules_par_compte": round(actifs_v.count() / len(par_compte), 2) if par_compte else 0,
        },
        "serie": serie, "libelles_saisies": [lib for _m, lib in SAISIES],
        "formules": formules, "sources": sources, "periodes": periodes,
        "plateformes": plateformes, "langues": langues, "pays": pays,
        "repart_vehicules": repart_vehicules, "energies": energies, "types": types, "marques": top_marques,
        "fonctions": fonctions,
    }


def graphiques(stats):
    """Données JSON des graphiques (Chart.js)."""
    serie = stats["serie"]
    return {
        "mois": [s["mois"] for s in serie],
        "inscriptions": [s["inscriptions"] for s in serie],
        "cumul": [s["cumul"] for s in serie],
        "actifs": [s.get("actifs") for s in serie],
        "saisies": {str(_(lib)): [s["saisies"][lib] for s in serie] for lib in stats["libelles_saisies"]},
        "formules": {"libelles": [str(f["libelle"]) for f in stats["formules"]],
                     "n": [f["n"] for f in stats["formules"]]},
        "plateformes": {"libelles": [str(p["libelle"]) for p in stats["plateformes"]],
                        "n": [p["n"] for p in stats["plateformes"]]},
    }


def lignes_csv(stats):
    """Tableau mensuel et indicateurs pour l'export CSV."""
    entete = [_("Mois"), _("Inscriptions"), _("Comptes cumulés"), _("Comptes actifs")] + \
             [str(_(lib)) for lib in stats["libelles_saisies"]]
    lignes = [entete]
    for s in stats["serie"]:
        lignes.append([s["mois"], s["inscriptions"], s["cumul"], s.get("actifs", "")] +
                      [s["saisies"][lib] for lib in stats["libelles_saisies"]])
    lignes.append([])
    lignes.append([_("Fonction"), _("Comptes utilisateurs"), _("Enregistrements"), _("Ajoutés en 30 jours")])
    for f in stats["fonctions"]:
        lignes.append([str(_(f["libelle"])), f["comptes"], f["enregistrements"],
                       "" if f["recents"] is None else f["recents"]])
    return lignes
