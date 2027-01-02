"""
Registre des paies nationales : le pays de la paie est le pays (nationalité) de la société du travailleur
(core.pays.pays_societe). Chaque pays a son moteur de calcul, sa devise, ses organismes et ses échéances.

    from utilisateurs.paie_pays import moteur, regles_paie
    moteur("FR")            -> module utilisateurs.paie_france (calculer_paie, lignes_fiche, ecritures_paie)
    regles_paie("GB")       -> dict : devise, libellés, organismes, échéances
    echeances_paie("US", 2026, 3) -> [{"cle": "impot", "echeance": date(2026, 4, 15), ...}, ...]

Belgique : moteur historique (paie_belgique, calcul dans PaieUtilisateur.calculer).
Autres pays européens : un module par pays dans utilisateurs/paie_ue/ (socle commun paie_ue/base.py).
Pays sans moteur national : paie belge (avertissement dans l'interface).
"""
import calendar
import re
from datetime import date, timedelta
from importlib import import_module

from django.utils.translation import gettext_lazy as _

from . import paie_ue

MOTEURS = {
    "DE": "utilisateurs.paie_allemagne",
    "FR": "utilisateurs.paie_france",
    "GB": "utilisateurs.paie_royaume_uni",
    "US": "utilisateurs.paie_etats_unis",
}

DEVISES = {"GB": ("GBP", "£"), "US": ("USD", "$"), "CH": ("CHF", "CHF"),
           "DK": ("DKK", "kr."), "SE": ("SEK", "kr"), "PL": ("PLN", "zł"), "CZ": ("CZK", "Kč"), "HU": ("HUF", "Ft"),
           "RO": ("RON", "lei")}


def devise(pays):
    """(code ISO, symbole) de la devise des montants de paie et de comptabilité du pays."""
    return DEVISES.get((pays or "").upper(), ("EUR", "€"))


def moteur(pays):
    """Module de calcul national, ou None (Belgique et pays sans moteur : paie belge)."""
    code = (pays or "").upper()
    if paie_ue.existe(code):
        return paie_ue.moteur(code)
    chemin = MOTEURS.get(code)
    return import_module(chemin) if chemin else None


def a_moteur_national(pays):
    return (pays or "").upper() in MOTEURS or paie_ue.existe(pays)


def est_paie_ue(pays):
    """Pays calculé par le socle commun européen (utilisateurs/paie_ue)."""
    return paie_ue.existe(pays)


# ------------------------------------------------------------------
# Échéances
# ------------------------------------------------------------------
def _mois_suivant(annee, mois):
    return (annee + 1, 1) if mois == 12 else (annee, mois + 1)


def _jour(annee, mois, jour):
    return date(annee, mois, min(jour, calendar.monthrange(annee, mois)[1]))


def _jour_ouvre_avant(d):
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def _jour_ouvre_apres(d):
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d


def _fin_mois_apres_trimestre(annee, mois):
    trimestre = (mois - 1) // 3 + 1
    m = trimestre * 3 + 1
    a = annee + 1 if m > 12 else annee
    m = 1 if m > 12 else m
    return _jour(a, m, 31)


def _antepenultieme_jour_ouvre(annee, mois):
    """Allemagne : cotisations dues le troisième jour ouvré avant la fin du mois de travail."""
    d = _jour(annee, mois, 31)
    ouvres = 0
    while True:
        if d.weekday() < 5:
            ouvres += 1
            if ouvres == 3:
                return d
        d -= timedelta(days=1)


def _echeance(regle, annee, mois):
    a, m = _mois_suivant(annee, mois)
    if regle == "j15_mois_suivant":
        return _jour(a, m, 15)
    if regle == "j10_mois_suivant":
        return _jour_ouvre_apres(_jour(a, m, 10))
    if regle == "j5_mois_suivant":
        return _jour(a, m, 5)
    if regle == "j22_mois_suivant":
        return _jour_ouvre_avant(_jour(a, m, 22))
    if regle == "antepenultieme_jour_ouvre":
        return _antepenultieme_jour_ouvre(annee, mois)
    if regle == "trimestre":
        return _fin_mois_apres_trimestre(annee, mois)
    if regle == "fin_mois_suivant":
        return _jour(a, m, 31)
    if regle == "fin_2e_mois_suivant":
        return _jour(*_mois_suivant(a, m), 31)
    if regle == "trimestre_j20":
        fin = _fin_mois_apres_trimestre(annee, mois)
        return _jour(fin.year, fin.month, 20)
    if regle == "trimestre_plus_3_mois":      # Danemark : T1 → 1er juillet, T2 → 1er octobre…
        m = ((mois - 1) // 3 + 1) * 3 + 4
        return date(annee + (m > 12), m - 12 if m > 12 else m, 1)
    if regle == "fin_mois":
        return _jour(annee, mois, 31)
    jour = re.fullmatch(r"j(\d+)_mois(_suivant)?", regle)
    if jour:
        return _jour(a, m, int(jour[1])) if jour[2] else _jour(annee, mois, int(jour[1]))
    return _jour(a, m, 15)


# ------------------------------------------------------------------
# Règles nationales
#   impot / social : (titre, explication de l'échéance, règle d'échéance, période "mois" ou "trimestre")
# ------------------------------------------------------------------
REGLES = {
    "BE": {
        "libelle_impot": _("Précompte professionnel"),
        "libelle_cotisations": _("ONSS"),
        "libelle_cotisations_patronales": _("Cotisations patronales"),
        "impot": (_("Précompte professionnel (SPF Finances)"),
                  _("Déclaration et paiement mensuels, au plus tard le 15 du mois suivant."),
                  "j15_mois_suivant", "mois"),
        "social": (_("ONSS (cotisations sociales)"),
                   _("Solde trimestriel à payer au plus tard le dernier jour du mois qui suit le trimestre "
                     "(provisions mensuelles selon votre régime)."), "trimestre", "trimestre"),
        "conseil": _("secrétariat social"),
    },
    "DE": {
        "libelle_impot": _("Lohnsteuer"),
        "libelle_cotisations": _("Cotisations sociales"),
        "libelle_cotisations_patronales": _("Cotisations patronales (SV, Umlagen, BG)"),
        "impot": (_("Lohnsteuer, Soli et Kirchensteuer (Finanzamt)"),
                  _("Lohnsteuer-Anmeldung et paiement au plus tard le 10 du mois suivant."),
                  "j10_mois_suivant", "mois"),
        "social": (_("Sozialversicherung (Krankenkassen / Minijob-Zentrale)"),
                   _("Beitragsnachweis et paiement le troisième jour ouvré avant la fin du mois travaillé."),
                   "antepenultieme_jour_ouvre", "mois"),
        "conseil": _("Steuerberater"),
    },
    "FR": {
        "libelle_impot": _("Prélèvement à la source"),
        "libelle_cotisations": _("Cotisations salariales"),
        "libelle_cotisations_patronales": _("Cotisations patronales (après RGDU)"),
        "impot": (_("Prélèvement à la source (DGFiP, via la DSN)"),
                  _("Reversé avec la DSN : le 15 du mois suivant (le 5 pour les entreprises de 50 salariés et plus)."),
                  "j15_mois_suivant", "mois"),
        "social": (_("URSSAF, AGIRC-ARRCO, mutuelle / prévoyance (DSN)"),
                   _("DSN mensuelle et paiement le 15 du mois suivant (le 5 pour 50 salariés et plus)."),
                   "j15_mois_suivant", "mois"),
        "conseil": _("expert-comptable"),
    },
    "GB": {
        "libelle_impot": _("PAYE income tax"),
        "libelle_cotisations": _("National Insurance"),
        "libelle_cotisations_patronales": _("Employer NI et pension"),
        "impot": (_("PAYE, National Insurance et prêts étudiants (HMRC)"),
                  _("FPS (RTI) à chaque paie ; paiement à HMRC au plus tard le 22 du mois suivant "
                    "(période fiscale du 6 au 5)."), "j22_mois_suivant", "mois"),
        "social": (_("Pension (auto-enrolment)"),
                   _("Cotisations salarié et employeur versées au fonds de pension au plus tard le 22 du mois "
                     "suivant."), "j22_mois_suivant", "mois"),
        "conseil": _("accountant"),
    },
    "US": {
        "libelle_impot": _("Federal income tax"),
        "libelle_cotisations": _("FICA"),
        "libelle_cotisations_patronales": _("Employer FICA, FUTA, SUTA"),
        "impot": (_("Retenues fédérales et d'État, FICA (IRS – EFTPS)"),
                  _("Dépôt mensuel : au plus tard le 15 du mois suivant (Form 941 trimestriel). "
                    "Retenue d'État : selon le calendrier de l'État."), "j15_mois_suivant", "mois"),
        "social": (_("FUTA et SUTA (chômage)"),
                   _("FUTA : dépôt trimestriel si le cumul dépasse 500 $ (Form 940 annuel) ; SUTA : déclaration "
                     "trimestrielle à l'État, à la fin du mois qui suit le trimestre."), "trimestre", "trimestre"),
        "conseil": _("CPA"),
    },
}


def regles_paie(pays):
    code = (pays or "").upper()
    nationales = paie_ue.module(code).REGLES if paie_ue.existe(code) else REGLES.get(code, REGLES["BE"])
    regles = dict(nationales)
    regles["code"] = code
    regles["devise"], regles["devise_symbole"] = devise(code)
    regles["moteur_national"] = a_moteur_national(code) or code == "BE"
    return regles


def echeance(pays, cle, annee, mois):
    """Échéance de paiement de l'impôt ("impot") ou des cotisations ("social") pour la paie de mois/annee."""
    regles = regles_paie(pays)
    return _echeance(regles[cle][2], annee, mois)


def periode(pays, cle, annee, mois):
    """(clé de regroupement, libellé) de la période de déclaration."""
    if regles_paie(pays)[cle][3] == "trimestre":
        t = (mois - 1) // 3 + 1
        return (annee, t), f"T{t} {annee}"
    return (annee, mois), f"{mois:02d}/{annee}"
