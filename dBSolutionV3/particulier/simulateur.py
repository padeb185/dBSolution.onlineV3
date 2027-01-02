"""
Simulateur d'achat d'un véhicule (formule Bronze) : prêt auto, taxes de mise en circulation, taxe de roulage
annuelle, immatriculation et plaques, puis rapport financier de l'éventuel achat (coût total, coût net, par mois,
par km) sur la durée de détention.

Pays : Belgique, France, Luxembourg, Pays-Bas, Allemagne, Autriche, Espagne, Italie, Royaume-Uni,
Suisse (26 cantons), Portugal, Irlande, Danemark, Suède, Finlande, Norvège, Pologne, Tchéquie,
Slovaquie, Hongrie, Slovénie, Roumanie, Bulgarie, Grèce, Chypre, Estonie, Lettonie, Lituanie, Monaco, États-Unis par État, Canada par province, Mexique par État (avec leurs régions).
Belgique : taxes_belgique.py ; autres pays : taxes_pays.py. Règles relevées sur des sources publiques (service-public.gouv.fr pour la France, sites spécialisés pour les
autres) : montants INDICATIFS, à vérifier sur les calculateurs officiels ; chaque montant peut être imposé à la main.
"""
from decimal import ROUND_HALF_UP, Decimal as D

from django.utils.translation import gettext as _

from . import taxes_belgique, taxes_pays
from .calculs import mensualite_pret


def r2(x):
    return D(str(x or 0)).quantize(D("0.01"), rounding=ROUND_HALF_UP)


# Immatriculation et plaques (estimations, hors plaque personnalisée)
FRAIS_IMMAT = {
    "BE": (D("30"), D("0"), D("1000")),     # plaque DIV 30 € (certificat inclus) ; plaque personnalisée 1 000 €
    "FR": (D("0"), D("35"), D("0")),        # carte grise comptée à part ; plaques ~35 €
    "LU": (D("55"), D("40"), D("0")),
    "NL": (D("50"), D("30"), D("0")),
    "DE": (D("30"), D("35"), D("12.80")),   # Wunschkennzeichen ~12,80 €
    "GB": (D("55"), D("0"), D("0")),        # first registration fee (voiture neuve)
    "ES": (D("100"), D("25"), D("0")), "IT": (D("101"), D("42"), D("0")), "AT": (D("200"), D("25"), D("0")),
}


# ==================================================================
# SIMULATION
# ==================================================================
def _nombre(d, cle, defaut=None, entier=False):
    v = d.get(cle)
    if v in (None, ""):
        return defaut
    try:
        return int(float(v)) if entier else float(v)
    except (TypeError, ValueError):
        return defaut


def simuler(d):
    pays = (d.get("pays") or "BE").upper()
    p = {
        "pays": pays,
        "region": taxes_pays.region_valide(pays, d.get("region") or ""),
        "energie": d.get("energie") or "essence",
        "co2": _nombre(d, "co2", 0),
        "kw": _nombre(d, "kw", 0),
        "cylindree": _nombre(d, "cylindree", 0, True),
        "masse": _nombre(d, "masse", None, True),
        "age": _nombre(d, "age", 0),                 # âge du véhicule (années) : 0 = neuf
    }
    # Belgique : norme du CO2, hybrides (CO2 combiné simple, puissance thermique seule), masse maximale, euronorme
    p.update({
        "co2_norme": (d.get("co2_norme") or "").upper(), "co2_simple": _nombre(d, "co2_simple"),
        "kw_thermique": _nombre(d, "kw_thermique"), "mma": _nombre(d, "mma", None, True),
        "places": _nombre(d, "places", None, True), "euro": _nombre(d, "euro", None, True),
        "cv_fiscaux": _nombre(d, "cv_fiscaux", None, True), "etiquette": d.get("etiquette") or "",
        "prix_neuf": _nombre(d, "prix_neuf"), "conso": _nombre(d, "conso"),
        "vendeur_particulier": bool(d.get("vendeur_particulier")),
        "importe": d.get("importe") or d.get("premiere_immatriculation_france"),
    })
    p["cv_be"] = taxes_belgique.cv_belges(p["cylindree"])
    prix = D(str(_nombre(d, "prix", 0)))

    # ---------------- Taxes à l'achat et taxe annuelle
    lignes_achat, annuel, notes, belgique, autres = [], D(0), [], None, None
    if pays == "BE":
        belgique = taxes_belgique.taxes(p, p["region"])
        libelle = _("Taxe de mise en circulation (BIV)") if belgique["region"] == "flandre" else _("Taxe de mise en circulation (TMC)")
        lignes_achat.append({"code": "tmc", "libelle": libelle, "montant": belgique["achat"]})
        annuel = belgique["annuelle"]
        notes.append(_("Belgique : %(cv)s CV fiscaux (cylindrée).") % {"cv": p["cv_be"]})
    else:
        autres = taxes_pays.taxes(p, pays, p["region"], prix)
        if autres:
            lignes_achat += autres["lignes"]
            annuel = autres["annuelle"]
            if pays == "FR":
                notes.append(_("France : %(cv)s CV fiscaux ; pas de taxe annuelle pour un particulier.") % {"cv": autres["cv"]})
        if autres and pays not in FRAIS_IMMAT and pays not in ("PL", "MC", "US", "CA", "MX"):
            autres["alertes"].append(_("Frais d'immatriculation et de plaques non comptés."))
    immat, plaques, perso = FRAIS_IMMAT.get(pays, (D(0), D(0), D(0)))
    if immat and not (pays == "GB" and p["age"]):
        lignes_achat.append({"code": "immatriculation", "libelle": _("Immatriculation"), "montant": immat})
    if plaques:
        lignes_achat.append({"code": "plaques", "libelle": _("Plaques"), "montant": plaques})
    if d.get("plaque_personnalisee") and perso:
        lignes_achat.append({"code": "plaque_perso", "libelle": _("Plaque personnalisée"), "montant": perso})
    # Montants imposés à la main
    for l in lignes_achat:
        force = d.get(f"force_{l['code']}")
        if force not in (None, ""):
            l["montant"], l["force"] = r2(force), True
    ensuite, avant = (autres["annuelle_ensuite"], autres["annees_avant"]) if autres else (annuel, 0)
    if d.get("force_annuel") not in (None, ""):
        annuel = ensuite = r2(d["force_annuel"])
    # Total des taxes d'achat saisi à la main (pays sans barème, ou montant connu) : remplace le détail
    if d.get("force_taxes_achat") not in (None, ""):
        lignes_achat = [{"code": "taxes_achat", "libelle": _("Taxes et immatriculation (montant saisi)"),
                         "montant": r2(d["force_taxes_achat"]), "force": True}]
    taxes_achat = r2(sum((l["montant"] for l in lignes_achat), D(0)))

    # ---------------- Prêt
    apport = D(str(_nombre(d, "apport", 0)))
    duree = _nombre(d, "duree_mois", 0, True)
    taux = D(str(_nombre(d, "taux", 0)))
    capital = max(prix - apport, D(0))
    pret = None
    if duree and capital:
        mensualite = mensualite_pret(capital, taux, duree)
        total_rembourse = r2(mensualite * duree)
        restant, r, tableau = capital, taux / 1200, []
        for n in range(1, duree + 1):
            i = restant * r
            restant = max(restant - (mensualite - i), D(0))
            if n % 12 == 0 or n == duree:
                tableau.append({"mois": n, "capital_restant": r2(restant)})
        pret = {"capital": r2(capital), "mensualite": mensualite, "duree_mois": duree, "taux": taux,
                "total_rembourse": total_rembourse, "cout_credit": r2(total_rembourse - capital), "tableau": tableau}

    # ---------------- Rapport financier sur la durée de détention
    annees = D(str(_nombre(d, "annees_detention", 5)))
    km_an = D(str(_nombre(d, "km_an", 15000)))
    conso = D(str(_nombre(d, "conso", 6)))              # L ou kWh / 100 km
    prix_energie = D(str(_nombre(d, "prix_energie", 1.75)))
    assurance = D(str(_nombre(d, "assurance_an", 0)))
    entretien = D(str(_nombre(d, "entretien_an", 0)))
    revente = d.get("valeur_revente")
    if revente in (None, ""):
        # Décote indicative : −20 % la première année puis −15 % par an
        decote = D("0.80") * D("0.85") ** max(int(annees) - 1, 0) if annees >= 1 else D(1)
        revente = r2(prix * decote)
    else:
        revente = r2(revente)
    energie_an = r2(km_an * conso / 100 * prix_energie)
    a_payer = max(annees - (autres or {}).get("annees_couvertes", 0), D(0))      # années de taxe annuelle
    circulation = r2(annuel * min(a_payer, avant) + ensuite * max(a_payer - avant, 0))
    if autres and autres.get("calendrier") and d.get("force_annuel") in (None, ""):      # taxe qui change chaque année avec l'âge
        circulation = r2(sum(autres["calendrier"][:int(annees)], D(0)))
    postes = [
        {"code": "prix", "libelle": _("Prix d'achat"), "montant": r2(prix)},
        {"code": "taxes_achat", "libelle": _("Taxes et immatriculation"), "montant": taxes_achat},
        {"code": "credit", "libelle": _("Coût du crédit"), "montant": pret["cout_credit"] if pret else D(0)},
        {"code": "taxe_annuelle", "libelle": _("Taxe de circulation"), "montant": circulation},
        {"code": "energie", "libelle": _("Carburant / énergie"), "montant": r2(energie_an * annees)},
        {"code": "assurance", "libelle": _("Assurance"), "montant": r2(assurance * annees)},
        {"code": "entretien", "libelle": _("Entretiens et réparations"), "montant": r2(entretien * annees)},
    ]
    postes = [x for x in postes if x["montant"]]
    cout_total = r2(sum((x["montant"] for x in postes), D(0)))
    cout_net = r2(cout_total - revente)
    mois = annees * 12
    km_total = km_an * annees
    return {
        "parametres": {**p, "cv_fiscaux": autres["cv"] if pays == "FR" else p["cv_be"] if pays == "BE" else None},
        "taxes_achat": {"lignes": [{**l, "libelle": str(l["libelle"])} for l in lignes_achat], "total": taxes_achat},
        "taxe_annuelle": annuel,
        "belgique": belgique,
        "taxes_pays": autres,
        "pret": pret,
        "rapport": {
            "annees": annees, "km_total": int(km_total), "energie_an": energie_an,
            "postes": [{**x, "libelle": str(x["libelle"])} for x in postes],
            "cout_total": cout_total, "valeur_revente": revente, "cout_net": cout_net,
            "cout_mois": r2(cout_net / mois) if mois else None,
            "cout_km": (cout_net / km_total).quantize(D("0.001")) if km_total else None,
            "budget_mensuel": r2((pret["mensualite"] if pret else D(0)) + (annuel + energie_an + assurance + entretien) / 12),
            "a_payer_achat": r2((apport if pret else prix) + taxes_achat),
        },
        "notes": [str(n) for n in notes] + [str(_("Montants indicatifs (règles 2027) : vérifiez sur les calculateurs officiels."))],
        "regions_fr": {k: v[0] for k, v in taxes_pays.REGIONS_FR.items()},
    }
