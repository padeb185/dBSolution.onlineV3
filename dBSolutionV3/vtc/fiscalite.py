"""
Imposition et rentabilité de l'activité VTC par période : jour (travaillé et calendrier), mois, année, depuis le début.

Activité : relevés de courses (nombre de courses, km, chiffre d'affaires brut HT, commission, net, revenu de la
société). Coûts des véhicules VTC datés dans la période : énergie (pleins, recharges, AdBlue), entretien et
réparations, coûts annuels (assurance, taxe de circulation…), taxe VTC propre à la région, amortissement.

Amortissement : plan comptable de l'immobilisation du véhicule (même immatriculation) ; à défaut, amortissement
économique = (prix d'achat − valeur de revente) / années de détention.

TVA sur les courses (taux du transport de personnes) :
    BE 6 % (AR n° 20, tableau A) ; FR 10 % (CGI art. 279 b quater) ; NL 9 % (tabel I, post b 9) ;
    DE 19 % (Mietwagen : le taux de 7 % du § 12 al. 2 n° 10 UStG ne vaut que pour les taxis).
TVA collectée = TVA des relevés, sinon CA brut × taux. TVA déductible estimée : énergie des véhicules VTC.

Belgique (tva_belgique) :
    • commissions des plateformes établies dans un autre État membre (ex. Uber B.V., Pays-Bas) : autoliquidation,
      TVA belge 21 % due (grille 55, base en grille 88) et déductible (grille 59) pour l'assujetti ordinaire ;
    • franchise des petites entreprises (art. 56bis du Code TVA, chiffre d'affaires annuel ≤ 25 000 € HTVA) : pas de
      TVA sur les courses ni de déduction ; la TVA autoliquidée reste due et devient une charge, comme la TVA
      payée sur l'énergie.

Impôt sur le résultat VTC de l'année :
    • société BE : 25 %, ou 20 % sur les 100 000 premiers euros (PME, conditions de l'art. 215 CIR 92) ;
    • société FR : 25 %, ou 15 % sur les 42 500 premiers euros (CGI art. 219 I b) ;
    • société NL : vennootschapsbelasting (compta.bilan_nl) ; LU : IRC + fonds pour l'emploi + ICC (compta.bilan_lu) ;
    • société DE : Körperschaftsteuer 15 % + Solidaritätszuschlag 5,5 % + Gewerbesteuer 3,5 % × Hebesatz ;
    • indépendant BE : cotisations sociales et IPP (compta.independant, paramètres de l'année).

Taxe VTC : Région de Bruxelles-Capitale, taxe sur les services de taxis (taxis de rue / VLC compris), 614,32 € par
vignette pour 2023, indexée chaque année (ordonnance du 9 juin 2022) ; montant saisi par l'exploitant prioritaire.
"""
import calendar
from datetime import date, timedelta
from decimal import Decimal

from django.utils import timezone
from django.utils.translation import gettext_lazy

from .models import ZERO, r2

TAUX_TVA_TRANSPORT = {"BE": Decimal("6"), "FR": Decimal("10"), "NL": Decimal("9"), "DE": Decimal("19")}

ISOC_BE = (Decimal("100000"), Decimal("20"), Decimal("25"))
IS_FR = (Decimal("42500"), Decimal("15"), Decimal("25"))
KST_DE, SOLI_DE, MESSZAHL_DE = Decimal("15"), Decimal("5.5"), Decimal("3.5")

TAUX_TVA_NORMAL_BE = Decimal("21")
SEUIL_FRANCHISE_BE = Decimal("25000")      # art. 56bis du Code TVA, chiffre d'affaires annuel HTVA

TAXE_TAXIS_BXL = Decimal("614.32")          # par vignette, montant 2023 (indexé chaque année)
TAXE_TAXIS_BXL_ANNEE = 2023


# ------------------------------------------------------------------ Périodes
def bornes_annee(annee, debut_activite=None, aujourdhui=None):
    aujourdhui = aujourdhui or timezone.localdate()
    debut = date(annee, 1, 1)
    if debut_activite and debut_activite.year == annee:
        debut = max(debut, debut_activite)
    fin = min(date(annee, 12, 31), aujourdhui)
    return debut, fin


def jours_travailles(releves, debut=None, fin=None):
    """Jours distincts couverts par au moins un relevé (du … au …), bornés à la période."""
    jours = set()
    for r in releves:
        d, f = r.date_debut, (r.date_fin or r.date_debut)
        if debut:
            d = max(d, debut)
        if fin:
            f = min(f, fin)
        while d <= f:
            jours.add(d)
            d += timedelta(days=1)
    return len(jours)


def mois_periode(debut, fin):
    """Nombre de mois (fractionnaire) entre deux dates incluses."""
    if fin < debut:
        return Decimal("0")
    jours = (fin - debut).days + 1
    return (Decimal(jours) * 12 / Decimal("365.25")).quantize(Decimal("0.01"))


# ------------------------------------------------------------------ Coûts datés d'un véhicule
def _dans(d, debut, fin):
    if d is None:
        return False
    if hasattr(d, "date"):
        d = timezone.localtime(d).date() if timezone.is_aware(d) else d.date()
    return (debut is None or d >= debut) and (fin is None or d <= fin)


def energie_periode(ex, debut, fin):
    """Énergie HT et TVA des pleins, recharges et AdBlue datés dans la période."""
    from adblue.models import AdBlue
    from core.pays import pays_societe
    from fuel.models import Fuel
    from fuel.totaux_energie import _ventiler
    from recharge.models import Electricite, RechargeCarburant

    ht = tva = ZERO
    pays = pays_societe(getattr(ex, "societe", None))
    lots = [
        (Fuel.objects.filter(voiture_exemplaire=ex), "prix_refuelling", lambda o: Fuel.TVA_CARBURANT.get(o.pays, 0)),
        (Electricite.objects.filter(voiture_exemplaire=ex), "prix_recharge",
         lambda o: RechargeCarburant.TVA_ELECTRICITE.get(o.pays or pays, 0)),
        (AdBlue.objects.filter(voiture_exemplaire=ex), "prix_adblue", lambda o: AdBlue.TVA_CARBURANT.get(o.pays, 0)),
    ]
    for qs, champ_prix, taux in lots:
        for o in qs:
            if not _dans(o.date, debut, fin):
                continue
            h, t = _ventiler(getattr(o, champ_prix), getattr(o, "montant_ht", None), getattr(o, "montant_tva", None),
                             taux(o))
            ht += h
            tva += t
    return r2(ht), r2(tva)


def entretien_periode(ex, debut, fin):
    from voiture.voiture_exemplaire.rentabilite import maintenances
    return r2(sum((Decimal(l["total"] or 0) for l in maintenances(ex)["lignes"] if _dans(l["date"], debut, fin)), ZERO))


def annuels_annee(ex, annee):
    from voiture.voiture_exemplaire.rentabilite import couts_annuels
    return r2(next((a["total"] for a in couts_annuels(ex)["annees"] if a["annee"] == annee), ZERO))


def amortissement_annuel(ex, annee):
    """(dotation de l'année, cumul fin d'année, source) : immobilisation comptable, sinon amortissement économique."""
    from .calculs import amortissement_vehicule
    a = amortissement_vehicule(ex, date(annee, 12, 31))
    if a:
        return r2(a["immobilisation"].dotation(annee)), r2(a["immobilisation"].cumul_fin(annee)), "comptable"
    f = getattr(ex, "financement", None) if hasattr(ex, "financement") else None
    if f is not None and f.mode in (f.Mode.ACHAT, f.Mode.CREDIT, f.Mode.LEASING) and f.date_debut:
        # Plan de la fiche Finances : (valeur + TVA non déductible − revente) / durée d'amortissement
        from voiture.voiture_exemplaire.financement import cout_rentabilite
        par_an = cout_rentabilite(f)["amortissement_annuel"]
        duree = int(f.duree_amortissement_annees or 0)
        if par_an and duree:
            debut = f.date_debut
            fin_plan = date(debut.year + duree, debut.month, min(debut.day, 28))
            if annee < debut.year or annee > fin_plan.year:
                return ZERO, (par_an * duree if annee > fin_plan.year else ZERO), "financement"
            jours = (min(date(annee, 12, 31), fin_plan) - max(date(annee, 1, 1), debut)).days + 1
            dotation = r2(par_an * Decimal(max(jours, 0)) / Decimal(366 if calendar.isleap(annee) else 365))
            ecoule = (min(date(annee, 12, 31), fin_plan) - debut).days + 1
            cumul = min(r2(par_an * Decimal(str(max(ecoule, 0) / 365.25))), r2(par_an * duree))
            return dotation, cumul, "financement"
    from voiture.voiture_exemplaire.rentabilite import date_depart, rentabilite
    try:
        r = rentabilite(ex)
    except Exception:
        return ZERO, ZERO, None
    base = r2(r["acquisition"]["total"] - r["valeur_revente"])
    if base <= 0:
        return ZERO, ZERO, None
    debut = date_depart(ex)
    fin = r["vente"]["date"] if r.get("vente") else timezone.localdate()
    annees = Decimal(str(max((fin - debut).days / 365.25, 1 / 12)))
    par_an = r2(base / annees)
    if annee < debut.year or annee > fin.year:
        return ZERO, ZERO, "economique"
    jours_annee = (min(date(annee, 12, 31), fin) - max(date(annee, 1, 1), debut)).days + 1
    dotation = r2(par_an * Decimal(jours_annee) / Decimal(366 if calendar.isleap(annee) else 365))
    cumul = min(r2(par_an * Decimal(str(max((min(date(annee, 12, 31), fin) - debut).days + 1, 0) / 365.25))), base)
    return dotation, cumul, "economique"


def financement_annee(ex, annee):
    """
    Financement du véhicule (fiche Finances du parc) pour l'année :
        achat comptant : rien ; crédit : intérêts de l'année ; leasing financier : intérêts de l'année
        (le véhicule reste amorti) ; renting : loyers HTVA + TVA non déductible de l'année et apport,
        sans amortissement (le véhicule n'appartient pas à la société).
    """
    f = getattr(ex, "financement", None) if hasattr(ex, "financement") else None
    if f is None:
        return None
    from voiture.voiture_exemplaire.financement import echeancier
    lignes = [l for l in echeancier(f) if l["date"].year == annee]
    ded = Decimal(f.tva_deductible_effective) / 100
    res = {"mode": f.mode, "libelle": f.get_mode_display(), "organisme": f.organisme, "loyers": ZERO,
           "interets": ZERO, "sans_amortissement": f.mode == f.Mode.RENTING, "objet": f}
    if f.mode == f.Mode.RENTING:
        apport = Decimal(f.apport or 0) if f.date_debut and f.date_debut.year == annee else ZERO
        tva_nd = (sum((l["tva"] for l in lignes), ZERO) + apport * Decimal(f.taux_tva or 0) / 100) * (1 - ded)
        res["loyers"] = r2(sum((l["mensualite"] for l in lignes), ZERO) + apport + tva_nd)
    elif f.mode in (f.Mode.CREDIT, f.Mode.LEASING):
        res["interets"] = r2(sum((l["interet"] for l in lignes), ZERO))
    return res


def taxe_vtc_annuelle(exploitant, code_pays):
    """(montant par véhicule, source) : saisi, sinon Bruxelles (taxe sur les services de taxis)."""
    if exploitant is not None and exploitant.taxe_vehicule is not None:
        return r2(exploitant.taxe_vehicule), "saisi"
    if (code_pays or "").upper() == "BE" and exploitant is not None and exploitant.region == "BXL":
        return TAXE_TAXIS_BXL, "bruxelles"
    return ZERO, None


def vehicule_actif(v, annee):
    debut = v.date_debut or date(annee, 1, 1)
    fin = v.date_fin or date(annee, 12, 31)
    return debut <= date(annee, 12, 31) and fin >= date(annee, 1, 1)


# ------------------------------------------------------------------ Impôts
def _deux_taux(base, seuil, bas, haut, reduit=True):
    b = max(Decimal(base or 0), ZERO)
    if not reduit:
        return r2(b * haut / 100)
    return r2(min(b, seuil) * bas / 100 + max(b - seuil, ZERO) * haut / 100)


def impot_resultat(resultat, code_pays, societe, exploitant, annee, ca_independant=None):
    """{"lignes": [(libellé, montant)], "total", "calcule"} — impôt estimé sur le résultat VTC de l'année."""
    from django.utils.translation import gettext as _
    pays = (code_pays or "").upper()
    b = max(Decimal(resultat or 0), ZERO)
    reduit = exploitant.taux_reduit if exploitant is not None else True
    lignes = []
    if getattr(societe, "est_independant", False) and pays == "BE":
        from compta.independant import estimations
        from compta.views_independant import parametres_annee
        est = estimations(ca_independant, parametres_annee(societe, annee), annee)
        lignes = [(_("Cotisations sociales (frais de gestion compris)"), est["cotisations"]),
                  (_("Impôt des personnes physiques et taxe communale (après bonification)"),
                   r2(est["contribuable"]["impot"] + est["contribuable"]["communal"] - est["contribuable"]["credit"]
                      - est["bonification"]))]
    elif pays == "BE":
        lignes = [(_("Impôt des sociétés (20 % jusqu'à 100 000 €, puis 25 %)") if reduit
                   else _("Impôt des sociétés (25 %)"), _deux_taux(b, *ISOC_BE, reduit=reduit))]
    elif pays == "FR":
        lignes = [(_("Impôt sur les sociétés (15 % jusqu'à 42 500 €, puis 25 %)") if reduit
                   else _("Impôt sur les sociétés (25 %)"), _deux_taux(b, *IS_FR, reduit=reduit))]
    elif pays == "NL":
        from compta.bilan_nl import vennootschapsbelasting
        lignes = [(_("Vennootschapsbelasting"), vennootschapsbelasting(b)[0])]
    elif pays == "LU":
        from compta.bilan_lu import FONDS_EMPLOI, icc, irc
        i = irc(b)
        lignes = [(_("Impôt sur le revenu des collectivités"), i),
                  (_("Fonds pour l'emploi"), r2(i * FONDS_EMPLOI / 100)), (_("Impôt commercial communal"), icc(b))]
    elif pays == "DE":
        kst = r2(b * KST_DE / 100)
        lignes = [(_("Körperschaftsteuer (15 %)"), kst), (_("Solidaritätszuschlag (5,5 %)"), r2(kst * SOLI_DE / 100))]
        if exploitant is not None and exploitant.hebesatz:
            lignes.append((_("Gewerbesteuer (3,5 %% × Hebesatz %(h)s %%)") % {"h": exploitant.hebesatz},
                           r2(b * MESSZAHL_DE / 100 * Decimal(exploitant.hebesatz) / 100)))
    else:
        return {"lignes": [], "total": ZERO, "calcule": False}
    total = r2(sum((m for _lib, m in lignes), ZERO))
    return {"lignes": lignes, "total": total, "calcule": True}


# ------------------------------------------------------------------ TVA belge
def tva_belgique(code_pays, exploitant, releves, totaux, tva_energie):
    """
    Belgique : grilles de la déclaration de TVA pour l'activité VTC de l'année (None hors Belgique).
        01 : courses au taux de 6 % (base) ; 54 : TVA due sur les courses ;
        88 : commissions reçues d'un prestataire d'un autre État membre (autoliquidation) ; 55 : TVA due dessus (21 %) ;
        59 : TVA déductible (énergie des véhicules VTC + TVA autoliquidée), sauf en franchise.
    """
    if (code_pays or "").upper() != "BE":
        return None
    franchise = exploitant is not None and getattr(exploitant, "regime_tva", "") == "FRANCHISE"
    commissions_ue = r2(sum((r.commission or ZERO for r in releves
                             if getattr(r, "plateforme", None) is not None
                             and getattr(r.plateforme, "autoliquidation", False)), ZERO))
    tva_autoliquidee = r2(commissions_ue * TAUX_TVA_NORMAL_BE / 100)
    brut = totaux["montant_brut"]
    if franchise:
        g01 = g54 = g59 = ZERO
        non_deductible = r2(tva_energie + tva_autoliquidee)
    else:
        g01 = r2(brut)
        tva_releves = r2(sum((r.tva or ZERO for r in releves), ZERO))
        g54 = tva_releves or r2(brut * TAUX_TVA_TRANSPORT["BE"] / 100)
        g59 = r2(tva_energie + tva_autoliquidee)
        non_deductible = ZERO
    return {
        "franchise": franchise, "commissions_ue": commissions_ue, "tva_autoliquidee": tva_autoliquidee,
        "grilles": {"01": g01, "54": g54, "88": commissions_ue, "55": tva_autoliquidee, "59": g59},
        "solde": r2(g54 + tva_autoliquidee - g59), "non_deductible": non_deductible,
        "seuil_franchise": SEUIL_FRANCHISE_BE, "depasse_franchise": franchise and brut > SEUIL_FRANCHISE_BE,
        "franchise_possible": (not franchise) and brut <= SEUIL_FRANCHISE_BE,
    }


# ------------------------------------------------------------------ Synthèse d'une année
def synthese_annee(societe, code_pays, exploitant, vehicules, releves, annee, aujourdhui=None):
    from .calculs import totaux
    aujourdhui = aujourdhui or timezone.localdate()
    rel = [r for r in releves if r.date_debut.year == annee]
    t = totaux(rel)
    debut, fin = bornes_annee(annee, min((r.date_debut for r in releves), default=None), aujourdhui)
    taxe_unitaire, source_taxe = taxe_vtc_annuelle(exploitant, code_pays)
    energie = tva_energie = entretien = annuels = amort = taxe = financement = ZERO
    par_vehicule = []
    for v in vehicules:
        if not vehicule_actif(v, annee):
            continue
        ex = v.voiture_exemplaire
        e_ht, e_tva = energie_periode(ex, date(annee, 1, 1), date(annee, 12, 31))
        ent = entretien_periode(ex, date(annee, 1, 1), date(annee, 12, 31))
        ann = annuels_annee(ex, annee)
        fi = financement_annee(ex, annee)          # ne pas écraser `fin` (fin de la période)
        if fi and fi["sans_amortissement"]:
            dot, cumul, source_amort = ZERO, ZERO, "renting"
        else:
            dot, cumul, source_amort = amortissement_annuel(ex, annee)
        cout_fin = (fi["loyers"] + fi["interets"]) if fi else ZERO
        km_v = sum((r.km or 0 for r in rel if r.vehicule_id == v.pk))
        energie, tva_energie, entretien, annuels, amort, taxe = (energie + e_ht, tva_energie + e_tva, entretien + ent,
                                                                 annuels + ann, amort + dot, taxe + taxe_unitaire)
        financement += cout_fin
        jours_an = Decimal(366 if calendar.isleap(annee) else 365)
        par_vehicule.append({
            "vehicule": v, "km": km_v, "energie": e_ht, "entretien": ent, "annuels": ann, "taxe": taxe_unitaire,
            "amort_jour": r2(dot / jours_an), "amort_mois": r2(dot / 12), "amort_annee": dot, "amort_cumul": cumul,
            "source_amort": source_amort, "financement": fi, "cout_financement": cout_fin,
            "cout_km": r2((e_ht + ent + ann + taxe_unitaire + dot + cout_fin) / km_v) if km_v else None,
        })
    tva_be = tva_belgique(code_pays, exploitant, rel, t, tva_energie)
    tva_nd = tva_be["non_deductible"] if tva_be else ZERO
    couts = r2(energie + entretien + annuels + taxe + amort + financement + tva_nd)
    revenu = t["revenu_societe"]
    resultat = r2(revenu - couts)
    from collections import defaultdict
    ca_ind = {"resultat": defaultdict(lambda: ZERO, {
        "chiffre_affaires": revenu, "services": r2(energie + entretien + annuels + financement + tva_nd),
        "autres_charges_exploitation": taxe, "amortissements": amort})}
    impot = impot_resultat(resultat, code_pays, societe, exploitant, annee, ca_ind)
    taux_tva = TAUX_TVA_TRANSPORT.get((code_pays or "").upper())
    tva_releves = r2(sum((r.tva or ZERO for r in rel), ZERO))
    if tva_releves:
        tva_collectee, source_tva = tva_releves, "releves"
    elif taux_tva is not None:
        tva_collectee, source_tva = r2(t["montant_brut"] * taux_tva / 100), "estimee"
    else:
        tva_collectee, source_tva = ZERO, None
    tva_deductible, tva_solde = r2(tva_energie), r2(tva_collectee - tva_energie)
    if tva_be:
        tva_collectee, tva_deductible, tva_solde = tva_be["grilles"]["54"], tva_be["grilles"]["59"], tva_be["solde"]
        if tva_be["franchise"]:
            source_tva = "franchise"
    return {
        "annee": annee, "totaux": t, "debut": debut, "fin": fin,
        "jours_travailles": jours_travailles(rel, date(annee, 1, 1), date(annee, 12, 31)),
        "jours_calendrier": max((fin - debut).days + 1, 0), "mois": mois_periode(debut, fin),
        "energie": r2(energie), "entretien": r2(entretien), "annuels": r2(annuels), "taxe_vtc": r2(taxe),
        "taxe_unitaire": taxe_unitaire, "source_taxe": source_taxe, "amortissement": r2(amort), "couts": couts,
        "financement": r2(financement),
        "revenu": revenu, "resultat": resultat, "impot": impot, "apres_impot": r2(resultat - impot["total"]),
        "taux_tva": taux_tva, "tva_collectee": tva_collectee, "source_tva": source_tva,
        "tva_deductible": tva_deductible, "tva_solde": tva_solde, "tva_be": tva_be, "tva_non_deductible": tva_nd,
        "par_vehicule": par_vehicule,
    }


# ------------------------------------------------------------------ Tableau par période
LIGNES = [
    # (clé, libellé, type) ; type : "int", "eur", "km"
    ("courses", gettext_lazy("Courses"), "int"),
    ("km", gettext_lazy("Kilomètres"), "km"),
    ("brut", gettext_lazy("Chiffre d'affaires brut HT"), "eur"),
    ("commission", gettext_lazy("Commissions des plateformes"), "eur"),
    ("net", gettext_lazy("Net des courses"), "eur"),
    ("revenu", gettext_lazy("Revenu de la société"), "eur"),
    ("energie", gettext_lazy("Énergie (carburant, électricité, AdBlue)"), "eur"),
    ("entretien", gettext_lazy("Entretien et réparations"), "eur"),
    ("annuels", gettext_lazy("Assurance, taxe de circulation et autres coûts annuels"), "eur"),
    ("taxe_vtc", gettext_lazy("Taxe VTC"), "eur"),
    ("amortissement", gettext_lazy("Amortissement des véhicules"), "eur"),
    ("financement", gettext_lazy("Financement (loyers de renting, intérêts de crédit et de leasing)"), "eur"),
    ("tva_non_deductible", gettext_lazy("TVA non déductible (franchise)"), "eur"),
    ("resultat", gettext_lazy("Résultat avant impôt"), "eur"),
    ("impot", gettext_lazy("Impôt estimé"), "eur"),
    ("apres_impot", gettext_lazy("Résultat après impôt"), "eur"),
]


def _valeurs(s):
    t = s["totaux"]
    return {"courses": Decimal(t["nb_courses"]), "km": Decimal(t["km"]), "brut": t["montant_brut"],
            "commission": t["commission"], "net": t["net"], "revenu": s["revenu"], "energie": s["energie"],
            "entretien": s["entretien"], "annuels": s["annuels"], "taxe_vtc": s["taxe_vtc"],
            "amortissement": s["amortissement"], "financement": s.get("financement", ZERO),
            "tva_non_deductible": s.get("tva_non_deductible", ZERO),
            "resultat": s["resultat"], "impot": s["impot"]["total"],
            "apres_impot": s["apres_impot"]}


def tableau_periodes(annee_courante, toutes):
    """
    Colonnes : jour travaillé, jour calendrier, mois, année (année choisie), depuis le début (toutes les années).
    `annee_courante` : synthèse de l'année ; `toutes` : liste des synthèses de chaque année d'activité.
    """
    v = _valeurs(annee_courante)
    tout = {k: sum((_valeurs(s)[k] for s in toutes), Decimal("0")) for k, _lib, _t in LIGNES}
    jt = annee_courante["jours_travailles"]
    jc = annee_courante["jours_calendrier"]
    mois = annee_courante["mois"]

    def div(x, n):
        return (x / Decimal(n)) if n else None

    lignes = []
    for cle, libelle, typ in LIGNES:
        if cle == "tva_non_deductible" and not v[cle] and not tout[cle]:
            continue                                # ligne utile seulement en franchise de TVA
        lignes.append({"cle": cle, "libelle": libelle, "type": typ,
                       "jour_travaille": div(v[cle], jt), "jour_calendrier": div(v[cle], jc),
                       "mois": div(v[cle], mois), "annee": v[cle], "tout": tout[cle]})

    def moyenne(num, den, src):
        return (src[num] / src[den]) if src[den] else None

    moyennes = {
        "brut_course": (moyenne("brut", "courses", v), moyenne("brut", "courses", tout)),
        "net_course": (moyenne("net", "courses", v), moyenne("net", "courses", tout)),
        "km_course": (moyenne("km", "courses", v), moyenne("km", "courses", tout)),
        "revenu_km": (moyenne("revenu", "km", v), moyenne("revenu", "km", tout)),
        "cout_km": (moyenne_couts(v), moyenne_couts(tout)),
        "resultat_km": (moyenne("resultat", "km", v), moyenne("resultat", "km", tout)),
        "courses_jour": (div(v["courses"], jt), None),
    }
    jours_tout = sum((s["jours_travailles"] for s in toutes), 0)
    moyennes["courses_jour"] = (div(v["courses"], jt), div(tout["courses"], jours_tout))
    return {"lignes": lignes, "moyennes": moyennes, "jours_travailles": jt, "jours_calendrier": jc, "mois": mois,
            "jours_travailles_tout": jours_tout}


def moyenne_couts(v):
    couts = (v["energie"] + v["entretien"] + v["annuels"] + v["taxe_vtc"] + v["amortissement"] + v["financement"]
             + v.get("tva_non_deductible", ZERO))
    return (couts / v["km"]) if v["km"] else None
