# -*- coding: utf-8 -*-
"""
Embrayages déduits des véhicules du référentiel, à partir des boîtes de vitesses attribuées
(voiture_boite/data/boites_auto.py) et des moteurs liés (couple, carburant, année).

    EMBRAYAGES_AUTO = {"Constructeur": [embrayages]}          (create_embrayage)
    embrayages_de(marque, ligne) -> [(constructeur, nom_du_type)]  (populate_voitures)

Chaque embrayage porte la liste des boîtes avec lesquelles il fonctionne (clé "boites") :
create_embrayage crée aussi ces liens embrayage → boîte.

Règles (indicatives) :
  - boîte automatique à convertisseur, e-CVT, réducteur électrique, transmission à vapeur,
    courroies, planétaire, présélective, Cotal, friction : pas d'embrayage à entretenir ;
  - boîte manuelle : mono-disque à sec (cône avant 1925, ressorts hélicoïdaux avant 1965, diaphragme
    ensuite), diamètre selon le couple, volant bi-masse (diesel ≥ 1997, couple élevé ≥ 2003),
    butée mécanique / à câble / hydraulique / concentrique selon l'époque, bi-disque au-delà de 600 Nm ;
  - double embrayage : à sec (DQ200, EDC, Powershift, DCT Hyundai/Kia, TCT) ou à bain d'huile
    (DQ250/381/400E, PDK, S tronic, M DCT, 7G/8G-DCT, supercars) ;
  - boîte robotisée / semi-automatique : mono-disque piloté par actionneur ;
  - compétition : multi-disque à sec (céramique / carbone), volant allégé ;
  - Multitronic : multi-disque à bain d'huile ; Variomatic : embrayage centrifuge.
"""
from voiture.voiture_boite.data.boites_auto import CAMIONS, VAG, _index_moteurs, boites_de
from voiture.voiture_modele.data.modeles import MODELES

SANS_EMBRAYAGE = ("bva", "tiptronic", "steptronic", "geartronic", "eat", "e-eat", "al4", "5g-tronic",
                  "7g-tronic", "9g-tronic", "zf", "aisin", "hydra-matic", "powerglide", "dynaflow", "powerflite",
                  "torqueflite", "ultramatic", "ford-o-matic", "e-cvt", "e-tech", "réducteur", "transmission",
                  "courroies", "planétaire", "présélective", "cotal", "friction")
DCT = ("dct", "dsg", "s tronic", "pdk", "edc", "powershift", "tct", "7g-dct", "8g-dct", "m dct", "e-dcs",
       "ldf", "ssg", "dkg")
ROBOT = ("robotisée", "f1 ", "isr", "e-gear", "smg", "sportomatic", "saxomat", "automatic stickshift",
         "self-shifter", "fluid drive", "hydraulique")

BUTEE = {"MECANIQUE": "mécanique", "ACABLE": "à câble", "HYDRAULIQUE": "hydraulique",
         "CONCENTRIQUES": "hydraulique concentrique", "AUTOMATIQUE": "actionneur"}
VOLANT = {"MONOMASSE": "mono-masse", "BIMASSE": "bi-masse", "ALLEGE": "allégé", "SEGMENTE": "compétition"}


def _diametre(couple):
    for limite, d in ((110, 180), (150, 190), (200, 200), (250, 215), (300, 228), (400, 240), (550, 250)):
        if couple <= limite:
            return d
    return 260


def _butee(annee, couple):
    if annee < 1960:
        return "MECANIQUE"
    if annee < 1995:
        return "ACABLE" if couple < 200 else "HYDRAULIQUE"
    if annee < 2005:
        return "ACABLE" if couple < 200 else "HYDRAULIQUE"
    return "CONCENTRIQUES"


def _volant(annee, couple, diesel):
    if diesel and annee >= 1997 or annee >= 2003 and couple >= 250 or annee >= 2010 and couple >= 200:
        return "BIMASSE"
    return "MONOMASSE"


def _e(**k):
    """Construit l'embrayage ; le nom résume toutes les caractéristiques (clé unique du catalogue)."""
    parties = [k.pop("libelle")]
    if k.get("diametre_mm"):
        parties.append(f"Ø{k['diametre_mm']} mm")
    if k.get("volant_moteur") in VOLANT:
        parties.append(f"volant {VOLANT[k['volant_moteur']]}")
    if k.get("butee_embrayage") in BUTEE:
        parties.append(f"butée {BUTEE[k['butee_embrayage']]}")
    k["nom_du_type"] = ", ".join(parties)
    k["remarques"] = k.get("remarques", "") + "Données indicatives"
    return k


def embrayage_pour(marque, boite, annee, couple, diesel, ch):
    """Caractéristiques de l'embrayage associé à une boîte, None si la boîte n'en a pas."""
    b = boite.casefold()
    if b in {"tiptronic s"}:
        return None
    if b.startswith("variomatic"):
        return _e(libelle="Embrayage centrifuge", type_embrayage="AUTOMATIQUE", type_lubrification="SEC",
                  volant_moteur="MONOMASSE", plateau_pression="AUTOMATIQUE", butee_embrayage="AUTOMATIQUE",
                  intervalle_remplacement_km=100000, remarques="Embrayage centrifuge à masselottes (DAF). ")
    if b.startswith("cvt multitronic"):
        return _e(libelle="Multi-disque à bain d'huile (Multitronic)", type_embrayage="MULTIDISQUE",
                  type_lubrification="BAIN_HUILE", volant_moteur="BIMASSE", plateau_pression="AUTOMATIQUE",
                  butee_embrayage="AUTOMATIQUE", intervalle_remplacement_km=200000,
                  remarques="Embrayages de marche avant/arrière intégrés à la boîte. ")
    if b.startswith(SANS_EMBRAYAGE) or b.startswith("cvt"):
        return None

    # Compétition
    if "(course)" in b or b.startswith("séquentielle"):
        moderne = annee >= 1970
        return _e(libelle="Multi-disque compétition" + (" carbone" if annee >= 1990 and "semi" in b else ""),
                  type_embrayage="MULTIDISQUE", type_lubrification="SEC",
                  volant_moteur="SEGMENTE" if moderne else "ALLEGE", plateau_pression="RENFORCE",
                  butee_embrayage="HYDRAULIQUE" if moderne else "MECANIQUE",
                  diametre_mm=(115 if annee >= 1990 else 184) if moderne else None,
                  intervalle_remplacement_km=5000, remarques="Embrayage de compétition : contrôle à chaque révision. ")

    # Double embrayage
    if b.startswith(DCT) or b.startswith("pdk"):
        sec = ("dq200" in b or b.startswith(("edc", "powershift", "tct")) or
               b.startswith("dct 7") and marque in {"Hyundai", "Hyundai N", "Kia", "Kia GT"} or
               b.startswith("s tronic") and ch <= 160)
        if b.startswith("s tronic") and sec:
            libelle = "Double embrayage à sec (DQ200)"
        else:
            libelle = "Double embrayage à sec" if sec else "Double embrayage à bain d'huile"
        return _e(libelle=libelle, type_embrayage="MULTIDISQUE",
                  type_lubrification="SEC" if sec else "BAIN_HUILE", volant_moteur="BIMASSE",
                  plateau_pression="AUTOMATIQUE", butee_embrayage="AUTOMATIQUE",
                  intervalle_remplacement_km=120000 if sec else 200000,
                  remarques="Double embrayage piloté par la mécatronique ; " +
                            ("usure à surveiller (adaptations / patinage). " if sec else
                             "lubrifié par l'huile de boîte (vidange régulière). "))

    camion = marque in CAMIONS or b.startswith(("bvm 8", "bvm 9", "bvm 1", "robotisée 12"))
    if camion:
        bi = couple > 1800
        return _e(libelle=("Bi-disque" if bi else "Mono-disque") + " à sec poids lourd" +
                          (" piloté" if b.startswith("robotisée") else ""),
                  type_embrayage="MULTIDISQUE" if bi else "MONDISQUE", type_lubrification="SEC",
                  volant_moteur="MONOMASSE", plateau_pression="CLASSIQUE" if annee >= 1965 else "HELICOIDAUX",
                  butee_embrayage="AUTOMATIQUE" if b.startswith("robotisée") else
                  "HYDRAULIQUE" if annee >= 1960 else "MECANIQUE",
                  diametre_mm=430 if annee >= 1990 else 380 if annee >= 1950 else 330,
                  intervalle_remplacement_km=400000 if annee >= 1990 else 200000)

    # Robotisée / semi-automatique
    if b.startswith(ROBOT):
        vide = b.startswith(("sportomatic", "saxomat", "automatic stickshift", "self-shifter", "fluid drive",
                             "hydraulique"))
        d = _diametre(couple)
        volant = "MONOMASSE" if vide else _volant(annee, couple, diesel)
        return _e(libelle="Mono-disque à sec à commande " + ("automatique (dépression / hydraulique)" if vide
                                                             else "robotisée"),
                  type_embrayage="MONDISQUE", type_lubrification="SEC", volant_moteur=volant,
                  plateau_pression="BIMASSE" if volant == "BIMASSE" else
                  "CLASSIQUE" if annee >= 1965 else "HELICOIDAUX",
                  butee_embrayage="MECANIQUE" if vide else "AUTOMATIQUE", diametre_mm=d,
                  intervalle_remplacement_km=40000 if b.startswith(("f1 ", "e-gear", "isr")) else 80000,
                  remarques="Embrayage piloté : usure accélérée en usage urbain. " if not vide else "")

    # Manuelle
    if annee < 1925:
        return _e(libelle="Embrayage à cône (garniture cuir)", type_embrayage="MECANIQUE",
                  type_lubrification="SEC", volant_moteur="MONOMASSE", plateau_pression="HELICOIDAUX",
                  butee_embrayage="MECANIQUE", intervalle_remplacement_km=20000,
                  remarques="Cône garni de cuir à graisser / regarnir. ")
    d = _diametre(couple)
    bi = couple > 600
    volant = _volant(annee, couple, diesel)
    if bi:
        volant = "MONOMASSE" if annee < 2000 else volant
    plateau = "BIMASSE" if volant == "BIMASSE" else "CLASSIQUE" if annee >= 1965 else "HELICOIDAUX"
    butee = _butee(annee, couple)
    libelle = ("Bi-disque à sec" if bi else "Mono-disque à sec") + \
              (" à ressorts" if plateau == "HELICOIDAUX" else "")
    return _e(libelle=libelle, type_embrayage="MULTIDISQUE" if bi else "MONDISQUE", type_lubrification="SEC",
              volant_moteur=volant, plateau_pression=plateau, butee_embrayage=butee,
              diametre_mm=240 if bi else d,
              intervalle_remplacement_km=(80000 if bi or d >= 250 else 150000) if annee >= 1980 else 80000,
              remarques=("Kit embrayage + volant bi-masse à contrôler ensemble. " if volant == "BIMASSE" else ""))


def _contexte(d):
    idx = _index_moteurs()
    eng = [idx[k] for m, c in d.get("moteurs", []) if (k := (m.casefold(), c.casefold())) in idx]
    annee = d.get("annee_debut") or (d.get("annee_fin") - 4 if d.get("annee_fin") else 2010)
    couple = max((e.get("couple_nm") or 0 for e in eng), default=0)
    ch = max((e.get("puissance_ch") or 0 for e in eng), default=0)
    diesel = any(e.get("carburant") == "DSL" for e in eng)
    if not couple:
        couple = int(ch * (2.2 if diesel else 1.4)) or 150
    return annee, couple, diesel, ch


def _calcul(marque, d):
    annee, couple, diesel, ch = _contexte(d)
    res = []
    for fab_boite, nom_boite in boites_de(marque, d):
        e = embrayage_pour(marque, nom_boite, annee, couple, diesel, ch)
        if e:
            res.append((e, (fab_boite, nom_boite)))
    return res


def embrayages_de(marque, d):
    """[(constructeur, nom_du_type), ...] pour une ligne de MODELES (clé explicite "embrayages" prioritaire)."""
    if d.get("embrayages"):
        return [tuple(x) for x in d["embrayages"]]
    vus, res = set(), []
    for e, _ in _calcul(marque, d):
        if e["nom_du_type"] not in vus:
            vus.add(e["nom_du_type"])
            res.append((marque, e["nom_du_type"]))
    return res


def _construire():
    cat = {}
    for marque, L in MODELES.items():
        for d in L:
            if d.get("embrayages"):
                continue
            for e, boite in _calcul(marque, d):
                fiche = cat.setdefault(marque, {}).setdefault(e["nom_du_type"], {**e, "boites": set()})
                fiche["boites"].add(boite)
    return {m: sorted(({**e, "boites": sorted(e["boites"])} for e in v.values()),
                      key=lambda e: e["nom_du_type"].casefold())
            for m, v in sorted(cat.items())}


EMBRAYAGES_AUTO = _construire()
