"""
Pays-Bas – auto van de zaak : bijtelling (loonheffing / inkomstenbelasting) et btw privégebruik.

Bijtelling (art. 13bis Wet LB 1964 / art. 3.20 Wet IB 2001) : % de la catalogusprijs (btw et bpm compris) par an,
au prorata des mois où la voiture est mise à disposition, moins la eigen bijdrage du travailleur.
  • Voitures non électriques : 22 %.
  • Voitures entièrement électriques (0 g CO2) : taux réduit sur la catalogusprijs jusqu'au plafond (cap),
    22 % au-delà, selon l'année de la datum eerste toelating (DET), figé pendant 60 mois à partir du 1er jour du
    mois suivant la DET ; ensuite, les règles de l'année où commence la nouvelle période de 60 mois.
        DET 2019 : 4 % jusqu'à 50 000 €   – 2020 : 8 % / 45 000 €   – 2021 : 12 % / 40 000 €
        DET 2022 : 16 % / 35 000 €        – 2023 et 2024 : 16 % / 30 000 €
        DET 2025 : 17 % / 30 000 €        – 2026 : 18 % / 30 000 €   – 2027 : 20 % / 30 000 €   – 2028 : 22 %
    Sources : Belastingdienst (« Ik ben werknemer en rijd privé in een auto van de zaak – wat is mijn bijtelling? »),
    SRA Advieswijzer Auto en fiscus, Rabobank (tableau DET / mois restants), Rendement (2027 : 20 %, 2028 : 22 %).
  • Pas de bijtelling si le travailleur prouve 500 km privés au plus par an (rittenregistratie, « Verklaring geen
    privégebruik ») ; voitures de plus de 15 ans (youngtimer) : 35 % de la valeur du jour – non calculés ici.

Btw privégebruik (beleidsbesluit BLKB 2012/639M) : forfait de 2,7 % de la catalogusprijs (btw et bpm compris)
par an, au prorata du temps de mise à disposition ; 1,5 % à partir de la 5e année suivant l'année de mise en
service (ou si la btw d'achat n'a pas été déduite). À déclarer dans la dernière aangifte de l'année, rubriek 1d
« Privégebruik ». La correction ne peut dépasser la btw déduite sur la voiture (plafond non calculé ici).
Mise en service : la date de 1re immatriculation de la fiche de paie est utilisée (à corriger pour une voiture
d'occasion achetée plus tard).
"""
from datetime import date
from decimal import Decimal

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

BIJTELLING_STANDAARD = Decimal("22")
# Année de la DET (ou du début d'une nouvelle période de 60 mois) → (taux réduit %, cap en €)
BIJTELLING_ELEKTRISCH = {
    2019: (Decimal("4"), Decimal("50000")),
    2020: (Decimal("8"), Decimal("45000")),
    2021: (Decimal("12"), Decimal("40000")),
    2022: (Decimal("16"), Decimal("35000")),
    2023: (Decimal("16"), Decimal("30000")),
    2024: (Decimal("16"), Decimal("30000")),
    2025: (Decimal("17"), Decimal("30000")),
    2026: (Decimal("18"), Decimal("30000")),
    2027: (Decimal("20"), Decimal("30000")),
}
PREMIERE_ANNEE_SANS_REDUCTION = 2028
PERIODE_MOIS = 60

BTW_PRIVE_TAUX = Decimal("2.7")
BTW_PRIVE_TAUX_REDUIT = Decimal("1.5")
BTW_PRIVE_ANNEES_TAUX_PLEIN = 5   # année de mise en service + 4 suivantes à 2,7 %, ensuite 1,5 %


def _mois_index(d):
    return d.year * 12 + d.month - 1


def regle_bijtelling(electrique, det, annee, mois):
    """(taux réduit %, cap €) applicable au mois donné, ou (22 %, None) ; None si la règle n'est pas connue."""
    if not electrique:
        return BIJTELLING_STANDAARD, None
    if det is None:
        return None
    debut = _mois_index(det) + 1                     # 1er jour du mois suivant la DET
    courant = annee * 12 + mois - 1
    if courant < debut:
        annee_regle = det.year
    else:
        n = (courant - debut) // PERIODE_MOIS
        annee_regle = (debut + n * PERIODE_MOIS) // 12
    if annee_regle >= PREMIERE_ANNEE_SANS_REDUCTION:
        return BIJTELLING_STANDAARD, None
    regle = BIJTELLING_ELEKTRISCH.get(annee_regle)
    return regle if regle else None


def bijtelling_mois(catalogusprijs, electrique, det, annee, mois):
    """Bijtelling brute d'un mois (avant eigen bijdrage), ou None si la règle n'est pas connue."""
    prix = Decimal(catalogusprijs or 0)
    regle = regle_bijtelling(electrique, det, annee, mois)
    if regle is None:
        return None
    taux, cap = regle
    if cap is None:
        annuel = prix * taux / 100
    else:
        annuel = min(prix, cap) * taux / 100 + max(prix - cap, ZERO) * BIJTELLING_STANDAARD / 100
    return annuel / 12


def btw_taux(annee, mise_en_service):
    if mise_en_service and annee >= mise_en_service.year + BTW_PRIVE_ANNEES_TAUX_PLEIN:
        return BTW_PRIVE_TAUX_REDUIT
    return BTW_PRIVE_TAUX


def voitures_societe(societe, annee):
    """
    Voitures de société des travailleurs (fiches de paie de l'année avec « voiture de société ») :
    une ligne par travailleur et voiture, bijtelling et btw privégebruik au prorata des mois.
    """
    from utilisateurs.models import PaieUtilisateur

    paies = (PaieUtilisateur.objects
             .filter(utilisateur__societe=societe, annee=annee, voiture_societe=True)
             .select_related("utilisateur").order_by("utilisateur_id", "mois"))
    groupes = {}
    for p in paies:
        cle = (p.utilisateur_id, p.voiture_valeur_catalogue, p.voiture_carburant, p.voiture_date_immatriculation)
        g = groupes.setdefault(cle, {"travailleur": str(p.utilisateur), "catalogusprijs": p.voiture_valeur_catalogue,
                                     "electrique": p.voiture_carburant == "electrique",
                                     "carburant": p.get_voiture_carburant_display(),
                                     "det": p.voiture_date_immatriculation, "mois": set(), "eigen_bijdrage": ZERO})
        if p.mois:
            g["mois"].add(int(p.mois))
            g["eigen_bijdrage"] += Decimal(p.voiture_contribution_personnelle or 0)
    lignes = []
    for g in groupes.values():
        mois = sorted(g["mois"])
        prix = Decimal(g["catalogusprijs"] or 0)
        bruto, inconnu = ZERO, not prix
        taux_vus = set()
        for m in mois:
            b = bijtelling_mois(prix, g["electrique"], g["det"], annee, m) if prix else None
            if b is None:
                inconnu = True
                continue
            bruto += b
            regle = regle_bijtelling(g["electrique"], g["det"], annee, m)
            taux_vus.add(regle)
        taux_btw = btw_taux(annee, g["det"])
        btw = (prix * taux_btw / 100 * len(mois) / 12) if prix else ZERO
        lignes.append({
            "travailleur": g["travailleur"], "carburant": g["carburant"], "electrique": g["electrique"],
            "catalogusprijs": prix, "det": g["det"], "mois": len(mois),
            "regles": sorted(((t, c) for t, c in taux_vus), key=lambda r: (r[0], r[1] or 0)),
            "bijtelling_bruto": bruto.quantize(Q2), "eigen_bijdrage": g["eigen_bijdrage"].quantize(Q2),
            "bijtelling": max(bruto - g["eigen_bijdrage"], ZERO).quantize(Q2),
            "taux_btw": taux_btw, "btw_privegebruik": btw.quantize(Q2),
            "incomplet": inconnu or (g["electrique"] and g["det"] is None),
        })
    lignes.sort(key=lambda l: l["travailleur"])
    return {
        "annee": annee, "lignes": lignes,
        "total_bijtelling": sum((l["bijtelling"] for l in lignes), ZERO),
        "total_btw": sum((l["btw_privegebruik"] for l in lignes), ZERO),
    }


def btw_privegebruik_total(societe, annee):
    """Btw privégebruik de l'année (rubriek 1d de la dernière aangifte) ; ZERO en cas d'erreur."""
    try:
        return voitures_societe(societe, annee)["total_btw"]
    except Exception:
        return ZERO
