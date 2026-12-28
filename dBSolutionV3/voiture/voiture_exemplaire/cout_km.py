"""
Coût au kilomètre par poste : carburant, recharge, AdBlue, entretien, freins, pneus, carrosserie,
mécanique, assurance, taxes… total, part de chaque poste (camembert) et €/km.

Source : la rentabilité du véhicule (rentabilite.rentabilite), montants HTVA. Kilomètres parcourus depuis
l'achat (km châssis − km d'achat, ou km de vente si le véhicule est vendu).
Coût complet : achat (prix, taxes, frais, loyers / intérêts de financement) + frais de vente parmi les coûts ;
déduits ensuite : revenus des locations, prix de revente HTVA des véhicules vendus et valeur de revente des
véhicules encore en flotte → coût net et coût net au km. Coût d'utilisation seul : sans achat ni revente.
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
    ("acquisition", (_("Achat (prix, taxes, frais, financement) et frais de vente"), "#1f2937")),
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
        # Coût d'achat complet (et frais de vente) ; la revente est déduite à part (voir deductions_revente)
        m["acquisition"] = r["acquisition"]["total"] + r["frais_vente"]
    return OrderedDict((k, r2(v)) for k, v in m.items())


def deductions_revente(r, avec_achat=True):
    """Montants déduits du coût (coût complet uniquement) :
    véhicule vendu (facture de vente émise) → prix de revente HTVA réel ;
    véhicule encore en flotte → valeur de revente (encodée ou estimée)."""
    if not avec_achat:
        return {"revente": ZERO, "revente_estimee": ZERO, "vendu": bool(r.get("vente"))}
    if r.get("vente"):
        return {"revente": r2(r["vente"]["prix_htva"]), "revente_estimee": ZERO, "vendu": True}
    return {"revente": ZERO, "revente_estimee": r2(r["valeur_revente"]), "vendu": False}


def _par_km(montant, km, q="0.001"):
    return (Decimal(montant) / km).quantize(Decimal(q), rounding=ROUND_HALF_UP) if km else None


def tableau(montants, km, revenus=ZERO, nb_locations=0, revente=ZERO, revente_estimee=ZERO, nb_vendus=0):
    """Lignes du tableau et données du camembert : poste, montant, €/km, part (%).
    Revenus des locations (HTVA) : déduits du coût pour le coût net (coût − revenus) et le coût net au km ;
    un coût net négatif = le véhicule (ou la flotte) rapporte plus qu'il ne coûte."""
    total = r2(sum(montants.values(), ZERO))
    revenus, revente, revente_estimee = r2(revenus), r2(revente), r2(revente_estimee)
    net = r2(total - revenus - revente - revente_estimee)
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
        "revenus": revenus, "nb_locations": nb_locations,
        "revenus_par_km": _par_km(revenus, km) if revenus else None,
        "revente": revente, "revente_estimee": revente_estimee, "nb_vendus": nb_vendus,
        "revente_par_km": _par_km(revente, km) if revente else None,
        "revente_estimee_par_km": _par_km(revente_estimee, km) if revente_estimee else None,
        "net": net,
        "net_par_km": _par_km(net, km),
        "net_par_100km": _par_km(net * 100, km, "0.01"),
        "couverture": (revenus / total * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if total and revenus else None,
        # Second camembert : tous les coûts (postes) et toutes les recettes (locations, revente)
        "camembert_global": [
            {"libelle": str(l["libelle"]), "montant": float(l["montant"]), "couleur": l["couleur"], "sens": "cout"}
            for l in lignes
        ] + [
            {"libelle": str(lib), "montant": float(v), "couleur": c, "sens": "recette"}
            for lib, v, c in ((_("Revenus des locations"), revenus, "#16a34a"),
                              (_("Prix de revente (véhicules vendus)"), revente, "#22c55e"),
                              (_("Valeur de revente (véhicules en flotte)"), revente_estimee, "#86efac"))
            if v > 0
        ],
        "total_recettes": r2(revenus + revente + revente_estimee),
    }


def cout_km_vehicule(ex, avec_achat=True):
    from .rentabilite import rentabilite
    r = rentabilite(ex)
    d = deductions_revente(r, avec_achat)
    t = tableau(postes_vehicule(r, avec_achat), r["km"], r["locations"]["htva"], r["locations"]["nb"],
                d["revente"], d["revente_estimee"], 1 if d["vendu"] else 0)
    t.update({"km_depart": r["km_depart"], "km_fin": r["km_fin"], "source_km_depart": r["source_km_depart"]})
    return t


def cout_km_flotte(exemplaires, avec_achat=True):
    """Total de la flotte + une ligne par véhicule.
    Coût de la flotte au km = coûts des véhicules qui ont roulé ÷ leurs kilomètres : un véhicule sans kilomètre
    parcouru est listé à part (ses coûts gonfleraient le coût au km de la flotte sans kilomètre en face).
    Revenus des locations (HTVA) repris par véhicule et pour la flotte : coût net = coût − revenus."""
    from .rentabilite import rentabilite
    cumul = OrderedDict((k, ZERO) for k in POSTES)
    km_total = 0
    revenus_total, nb_locations = ZERO, 0
    revente_total, revente_estimee_total, nb_vendus = ZERO, ZERO, 0
    vehicules, sans_km = [], []
    for ex in exemplaires:
        try:
            r = rentabilite(ex)
        except Exception:
            continue
        montants = postes_vehicule(r, avec_achat)
        revenus = r["locations"]["htva"]
        d = deductions_revente(r, avec_achat)
        t = tableau(montants, r["km"], revenus, r["locations"]["nb"], d["revente"], d["revente_estimee"],
                    1 if d["vendu"] else 0)
        if not t["total"] and not revenus:
            continue
        principal = max(t["lignes"], key=lambda l: l["montant"]) if t["lignes"] else None
        energie = montants["carburant"] + montants["electricite"] + montants["adblue"]
        ligne = {"exemplaire": ex, "km": r["km"], "total": t["total"], "par_km": t["par_km"],
                 "energie_par_km": _par_km(energie, r["km"]) if energie else None,
                 "par_100km": t["par_100km"], "principal": principal,
                 "revenus": t["revenus"], "nb_locations": t["nb_locations"], "net": t["net"],
                 "net_par_km": t["net_par_km"], "source_km_depart": r["source_km_depart"],
                 "vendu": d["vendu"], "revente": d["revente"], "revente_estimee": d["revente_estimee"],
                 "postes": {l["code"]: l for l in t["lignes"]}}
        if not r["km"]:
            sans_km.append(ligne)
            continue
        for k, v in montants.items():
            cumul[k] += v
        km_total += r["km"]
        revenus_total += revenus
        nb_locations += r["locations"]["nb"]
        revente_total += d["revente"]
        revente_estimee_total += d["revente_estimee"]
        nb_vendus += 1 if d["vendu"] else 0
        vehicules.append(ligne)
    vehicules.sort(key=lambda v: -(v["par_km"] or 0))
    res = tableau(cumul, km_total, revenus_total, nb_locations, revente_total, revente_estimee_total, nb_vendus)
    res.update({"vehicules": vehicules, "sans_km": sans_km,
                "sans_km_total": r2(sum((v["total"] for v in sans_km), ZERO)),
                "sans_km_revenus": r2(sum((v["revenus"] for v in sans_km), ZERO))})
    return res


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
