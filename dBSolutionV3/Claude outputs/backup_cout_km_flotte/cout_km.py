"""
Coût au kilomètre par poste : carburant, recharge, AdBlue, entretien, freins, pneus, carrosserie,
mécanique, assurance, taxes… total, part de chaque poste (camembert) et €/km.

Source : la rentabilité du véhicule (rentabilite.rentabilite), montants HTVA. Kilomètres parcourus depuis
l'achat (km châssis − km d'achat, ou km de vente si le véhicule est vendu).
Perte de valeur = coût d'acquisition (prix, taxes, frais, loyers / intérêts de financement) + frais de vente
− valeur de revente ; elle peut être exclue (coût d'utilisation seul).
"""
from collections import OrderedDict
from decimal import Decimal, ROUND_HALF_UP

from django.utils.translation import gettext_lazy as _

ZERO = Decimal("0.00")

# Postes (ordre d'affichage) : code → (libellé, couleur du camembert)
POSTES = OrderedDict([
    ("carburant", (_("Carburant"), "#2563eb")),
    ("electricite", (_("Recharges électriques"), "#16a34a")),
    ("adblue", (_("AdBlue"), "#0891b2")),
    ("entretien", (_("Entretien"), "#db2777")),
    ("freins", (_("Freins"), "#dc2626")),
    ("pneus", (_("Pneus et géométrie"), "#4b5563")),
    ("mecanique", (_("Mécanique (moteur, transmission)"), "#7c3aed")),
    ("carrosserie", (_("Carrosserie et vitrage"), "#1e3a8a")),
    ("esthetique", (_("Nettoyage et esthétique"), "#14b8a6")),
    ("autres_interventions", (_("Autres interventions"), "#a3a3a3")),
    ("assurance", (_("Assurance"), "#0ea5e9")),
    ("taxes", (_("Taxes, vignettes et contrôle technique"), "#84cc16")),
    ("autres_frais", (_("Autres frais annuels"), "#d4d4d4")),
    ("perte_valeur", (_("Perte de valeur (achat − revente)"), "#1f2937")),
])

# Type de maintenance → poste
TYPES_POSTE = {
    "entretien": ("entretien", "LUBRIFICATION", "niveaux", "checkup", "checkup_track", "COURROIE_DISTRI",
                  "CHAINE_DISTRI", "COURROIE_ACCESS", "RODAGE", "ESSUYAGE", "ECLAIRAGE", "BATTERIE"),
    "freins": ("freins", "TAMBOURS", "NETTOYAGE_FREINS", "FREIN_MAIN", "FREIN_MAIN_HYDRAULIQUE",
               "RENOVATION_MACHOIRES", "ABS", "ESP"),
    "pneus": ("pneus", "CREVAISON", "GEOMETRIE", "GEOMETRIE_COURSE", "ROULEMENT"),
    "carrosserie": ("CARROSSERIE_INTERNE", "CARROSSERIE_EXTERNE", "ACCIDENT", "VITRAGE"),
    "esthetique": ("nettoyage_exterieur", "nettoyage_interieur", "POLISH", "DECONTAMINATION", "CIRE", "CERAMIQUE"),
    "mecanique": ("REMPLACEMENT_MOTEUR", "CULASSE", "BAS_MOTEUR", "TURBO", "MONTAGE_TURBO", "ADMISSION",
                  "INJECTION", "ALLUMAGE", "ELECTRONIQUE_MOTEUR", "REFROIDISSEMENT", "ECHAPPEMENT", "ALTERNATEUR",
                  "remplacement_boite", "remplacement_bte_auto", "BOITE", "BOITE_AUTO", "EMBRAYAGE", "CARDAN",
                  "ARBRE_TRANSMISSION", "BOITE_TRANSFERT", "silent_bloc", "jeux_pieces", "CLIMATISATION"),
}
POSTE_DU_TYPE = {t: poste for poste, types in TYPES_POSTE.items() for t in types}

ANNUELS_POSTE = {"ASSURANCE": "assurance", "TAXE_CIRCULATION": "taxes", "VIGNETTE": "taxes",
                 "CONTROLE_TECHNIQUE": "taxes"}


def r2(x):
    return Decimal(x or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def postes_vehicule(r, avec_achat=True):
    """{poste: montant HTVA} à partir du résultat de rentabilite(ex)."""
    m = OrderedDict((k, ZERO) for k in POSTES)
    for cle, l in r["energie"].items():
        m["carburant" if cle in ("carburant", "carburant_estime") else cle] += l["ht"]
    for l in r["maintenances"]["lignes"]:
        m[POSTE_DU_TYPE.get(l.get("code") or "", "autres_interventions")] += l["total"]
    for annee in r["couts_annuels"]["annees"]:
        for l in annee["lignes"]:
            m[ANNUELS_POSTE.get(l["type"], "autres_frais")] += l["montant"]
    if avec_achat:
        perte = r["cout_net"] - r["utilisation"]
        m["perte_valeur"] = max(perte, ZERO)
    return OrderedDict((k, r2(v)) for k, v in m.items())


def tableau(montants, km):
    """Lignes du tableau et données du camembert : poste, montant, €/km, part (%)."""
    total = r2(sum(montants.values(), ZERO))
    lignes = []
    for code, montant in montants.items():
        if not montant:
            continue
        libelle, couleur = POSTES[code]
        lignes.append({
            "code": code, "libelle": libelle, "couleur": couleur, "montant": montant,
            "par_km": (montant / km).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) if km else None,
            "par_100km": (montant / km * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if km else None,
            "part": (montant / total * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if total else ZERO,
        })
    return {
        "lignes": lignes, "total": total, "km": km,
        "par_km": (total / km).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) if km else None,
        "par_100km": (total / km * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if km else None,
        "camembert": [{"libelle": str(l["libelle"]), "montant": float(l["montant"]), "couleur": l["couleur"]}
                      for l in lignes],
    }


def cout_km_vehicule(ex, avec_achat=True):
    from .rentabilite import rentabilite
    r = rentabilite(ex)
    return tableau(postes_vehicule(r, avec_achat), r["km"])


def cout_km_flotte(exemplaires, avec_achat=True):
    """Total de la flotte (somme des postes et des km) + une ligne par véhicule."""
    from .rentabilite import rentabilite
    cumul = OrderedDict((k, ZERO) for k in POSTES)
    km_total = 0
    vehicules = []
    for ex in exemplaires:
        try:
            r = rentabilite(ex)
        except Exception:
            continue
        montants = postes_vehicule(r, avec_achat)
        t = tableau(montants, r["km"])
        if not t["total"]:
            continue
        for k, v in montants.items():
            cumul[k] += v
        km_total += r["km"]
        principal = max(t["lignes"], key=lambda l: l["montant"]) if t["lignes"] else None
        energie = montants["carburant"] + montants["electricite"] + montants["adblue"]
        vehicules.append({"exemplaire": ex, "km": r["km"], "total": t["total"], "par_km": t["par_km"],
                          "energie_par_km": (energie / r["km"]).quantize(Decimal("0.001")) if r["km"] and energie else None,
                          "par_100km": t["par_100km"], "principal": principal,
                          "postes": {l["code"]: l for l in t["lignes"]}})
    vehicules.sort(key=lambda v: (v["par_km"] is None, -(v["par_km"] or 0)))
    return {**tableau(cumul, km_total), "vehicules": vehicules}


# Postes d'entretien suivis « depuis l'achat » (fiche du véhicule)
POSTES_DEPUIS_ACHAT = ("entretien", "pneus", "freins", "mecanique", "carrosserie", "esthetique", "autres_interventions")


def couts_depuis_achat(ex):
    """
    Coûts moyens estimés depuis l'achat (HTVA) des postes d'entretien : total, €/km et €/100 km
    sur les kilomètres parcourus depuis l'achat. None si le calcul est impossible.
    """
    from .rentabilite import rentabilite
    try:
        r = rentabilite(ex)
    except Exception:
        return None
    montants = postes_vehicule(r, avec_achat=False)
    choisis = OrderedDict((k, montants[k]) for k in POSTES_DEPUIS_ACHAT if montants.get(k))
    if not choisis:
        return {"km": r["km"], "lignes": [], "total": None}
    t = tableau(choisis, r["km"])
    total = {"montant": t["total"], "par_km": t["par_km"], "par_100km": t["par_100km"]}
    return {"km": r["km"], "lignes": t["lignes"], "total": total}
