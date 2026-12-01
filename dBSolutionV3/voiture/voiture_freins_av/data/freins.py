"""
Référentiel des systèmes de freinage d'origine (avant / arrière) par marque, modèle,
génération, phase et variante.

Source : catalogue en ligne Brembo (bremboparts.com/europe), cotes « disques », « tambours »
et « étriers » par version, vérifiées décembre 2026. Seules les cotes lues au catalogue
sont saisies : un champ inconnu reste à None (jamais extrapolé).

Une règle :
    (marques, regex_modele, generations, phases, regex_variante, [systèmes AV], [systèmes AR])
- marques       : ensemble de noms de marque (comparaison insensible à la casse) ;
- regex_modele  : appliquée au nom du modèle ;
- generations   : ensemble de codes de génération (None = toutes) ;
- phases        : ensemble de phases (None = toutes) ;
- regex_variante: appliquée au nom de la variante (None = toutes) ;
- systèmes      : plusieurs systèmes possibles pour une même variante (selon équipement,
                  marché ou date) → tous sont liés au modèle, la remarque précise le cas.
La première règle qui correspond est retenue (règles spécifiques avant règles générales).
"""
import re


def D(diam, ep=None, mini=None, ventile=True, etrier="", pistons=None, rem=""):
    """Frein à disque."""
    return {
        "type_frein": "DISQUE",
        "type_disques": "VENTILE" if ventile else "MONOBLOC_PLEIN",
        "diametre": diam, "epaisseur": ep, "epaisseur_min": mini,
        "marque_etrier": etrier, "nombre_pistons": pistons, "remarques": rem,
    }


def T(diam, maxi=None, rem=""):
    """Frein à tambour."""
    return {
        "type_frein": "TAMBOUR", "diametre_tambour": diam, "diametre_max_tambour": maxi,
        "remarques": rem,
    }


VW = {"volkswagen", "vw"}
PEUGEOT = {"peugeot"}
RENAULT = {"renault"}
BMW = {"bmw"}
FORD = {"ford"}
MERCEDES = {"mercedes-benz", "mercedes"}
SKODA = {"skoda", "škoda"}
OPEL = {"opel"}
TOYOTA = {"toyota"}

REGLES = [
    # ───────────── Volkswagen Golf VII (Mk7) ─────────────
    (VW, r"^Golf$", {"Mk7"}, None, r"^R ",
     [D(340, 30, 27)],
     [D(310, 22, 20), D(272, 10, 8, ventile=False, rem="Selon marché")]),
    (VW, r"^Golf$", {"Mk7"}, None, r"^(GTD|GTE)",
     [D(312, 25, 22.8)],
     [D(272, 10, 8, ventile=False)]),
    (VW, r"^Golf$", {"Mk7"}, {"2"}, r"^1\.5 TSI 150",
     [D(276, 24, 21)],
     []),
    (VW, r"^Golf$", {"Mk7"}, {"2"}, r"^1\.5 TSI 130",
     [D(288, 25)],
     []),
    (VW, r"^Golf$", {"Mk7"}, None, r"^1\.[02] TSI",
     [D(288, 25)],
     [D(272, 10, 8, ventile=False), D(253, 10, 7, ventile=False, rem="Selon version")]),

    # ───────────── Peugeot 308 ─────────────
    (PEUGEOT, r"^308$", {"T9"}, None, r"^GTi",
     [D(330, 30, 28)],
     [D(290, 12, 10, ventile=False), D(268, 12, 10, ventile=False, rem="Selon version")]),
    (PEUGEOT, r"^308$", {"T9"}, None, r"^GT ",
     [D(330, 30, 28), D(266, 22, 20, rem="Selon version")],
     [D(268, 12, 10, ventile=False), D(290, 12, 10, ventile=False, rem="Selon version"),
      D(249, 10, 8, ventile=False, rem="Selon version")]),
    (PEUGEOT, r"^308$", {"T9"}, None, r"(THP|BlueHDi|PureTech|e-HDi)",
     [D(283, 26, 24, etrier="Mando", rem="Système Mando"),
      D(266, 22, 20, etrier="Teves", pistons=1, rem="Système Teves"),
      D(302, 26, 24, etrier="Bosch", pistons=1, rem="Système Bosch")],
     [D(249, 9, 7, ventile=False), D(268, 12, 10, ventile=False, rem="Selon version"),
      D(249, 10, 8, ventile=False, rem="Selon version")]),
    (PEUGEOT, r"^308$", {"T7"}, None, r"^2\.0 HDi",
     [D(302, 26, 24.5)],
     [D(249, 9, 7, ventile=False), D(268, 12, 10, ventile=False, rem="Selon version")]),

    # ───────────── Peugeot 208 I ─────────────
    (PEUGEOT, r"^208$", {"A9"}, None, r"^(?!GTi)",
     [D(266, rem="Version de base"), D(302, rem="Versions puissantes")],
     [T(203, rem="Tambours de série"), D(None, rem="Disques AR sur certaines versions")]),

    # ───────────── Renault Clio ─────────────
    (RENAULT, r"^Clio$", {"BF"}, None, r"^1\.3 TCe 130",
     [D(None, etrier="CBI")],
     [D(260, 8, 7, ventile=False)]),
    (RENAULT, r"^Clio$", {"BF"}, None, r"^(?!E-Tech)",
     [D(258, 22, 19.8, etrier="CBI", pistons=1)],
     [T(227, rem="Tambours"), D(260, 8, 7, ventile=False, rem="Disques AR selon version")]),
    (RENAULT, r"^Clio$", {"X98"}, None, r"^(?!RS)",
     [D(258, 22, 19.8)],
     [T(203), T(230, rem="Selon version")]),
    (RENAULT, r"^Clio$", {"R"}, None, r"^2\.0 16v",
     [D(280, 24, 21.8)],
     [D(240, 8, 7, ventile=False)]),
    (RENAULT, r"^Clio$", {"R"}, None, r"^1\.2 16v",
     [D(260, 22)],
     []),

    # ───────────── Renault Mégane ─────────────
    (RENAULT, r"^M[ée]gane$", {"B9A"}, None, r"^RS",
     [D(355, 28, 26)],
     [D(290, 11, 9.5, ventile=False, etrier="TRW", pistons=1, rem="4 roues directrices"),
      D(260, 8, 7, ventile=False, rem="Sans 4 roues directrices")]),
    (RENAULT, r"^M[ée]gane$", {"B9A"}, None, r"^GT ",
     [D(320, 28, 25.4, etrier="Akebono", pistons=1)],
     [D(260, 8, 7, ventile=False), D(290, 11, 9.5, ventile=False, rem="4 roues directrices")]),
    (RENAULT, r"^M[ée]gane$", {"B9A"}, None, r"^1\.5 dCi 90",
     [D(280, 24, 21.8)],
     []),
    (RENAULT, r"^M[ée]gane$", {"Z"}, None, r"^RS",
     [D(340, 28, 26, etrier="Brembo")],
     [D(290, 11, 9.5, ventile=False, etrier="TRW", pistons=1)]),
    (RENAULT, r"^M[ée]gane$", {"Z"}, None, r"^2\.0 TCe",
     [D(296, 26, 23.4)],
     [D(260, 8, 7, ventile=False)]),
    (RENAULT, r"^M[ée]gane$", {"Z"}, None, r"^(1\.4 TCe|1\.6 dCi)",
     [D(280, 24, 21.8)],
     [D(260, 8, 7, ventile=False)]),

    # ───────────── BMW Série 3 F30 ─────────────
    (BMW, r"^S[ée]rie 3$", {"F30"}, None, r"^(335|340|330d|335d)",
     [D(340, 30, 28.4), D(370, etrier="Brembo", pistons=4, rem="Freins M Sport")],
     [D(345, 24, 22.4), D(345, etrier="Brembo", pistons=2, rem="Freins M Sport")]),
    (BMW, r"^S[ée]rie 3$", {"F30"}, {"2"}, r"^320d",
     [D(300, 22, 20.4), D(312, 24, 22.4, rem="Selon version"),
      D(370, etrier="Brembo", pistons=4, rem="Freins M Sport")],
     [D(330, 20), D(345, 24, 22.4, etrier="Brembo", pistons=2, rem="Freins M Sport")]),
    (BMW, r"^S[ée]rie 3$", {"F30"}, None, r"^(320|318|325|328)",
     [D(312, 24, 22.4, etrier="Bosch", pistons=1),
      D(370, etrier="Brembo", pistons=4, rem="Freins M Sport")],
     [D(300, 20, 18.4), D(345, 24, 22.4, etrier="Brembo", pistons=2, rem="Freins M Sport")]),
    (BMW, r"^S[ée]rie 3$", {"E90"}, {"1"}, r"^320d 163",
     [D(300, 24, 22.4)],
     []),

    # ───────────── Ford Focus III ─────────────
    (FORD, r"^Focus$", {"C346"}, None, r"^RS",
     [D(350, 25, 23)],
     [D(302, 11, 9, ventile=False)]),
    (FORD, r"^Focus$", {"C346"}, None, r"(1\.5 EcoBoost|1\.6 EcoBoost)",
     [D(300, 25, 23, etrier="ATE", pistons=1)],
     [D(271, 11, 9, ventile=False, etrier="ATE", pistons=1)]),
    (FORD, r"^Focus$", {"C346"}, None, r"^(?!ST|RS)",
     [D(278, 25, 23, etrier="ATE", pistons=1)],
     [T(228, 230.2, rem="Tambours"),
      D(271, 11, 9, ventile=False, etrier="ATE", pistons=1, rem="Disques AR selon version")]),

    # ───────────── Mercedes-Benz Classe C ─────────────
    (MERCEDES, r"^Classe C$", {"W205"}, None, r"^C 200 184",
     [D(305, 28, 25.4)],
     []),
    (MERCEDES, r"^Classe C$", {"W205"}, None, r"^C 250 211",
     [D(318, 30, 27.4)],
     [D(300, 22, 19.4)]),
    (MERCEDES, r"^Classe C$", {"W205"}, None, r"^C 300 245",
     [D(330, 32, 29.4), D(342, etrier="Brembo", pistons=4, rem="Pack sport")],
     []),
    (MERCEDES, r"^Classe C$", {"W204"}, None, r"^C 220 CDI",
     [D(295, 28, 26, etrier="TRW", pistons=1)],
     [D(None, etrier="ATE", pistons=1)]),
    (MERCEDES, r"^Classe C$", {"W203"}, None, r"^C 220 CDI",
     [D(288, 25), D(330, 28, 26, rem="Pack sport")],
     [D(290, 10, 8.3, ventile=False, rem="Pack sport")]),
    (MERCEDES, r"^Classe C$", {"W202"}, None, r"^C 220 CDI",
     [D(284, 22, 19.4, etrier="Lucas", pistons=1)],
     [D(258, 9, 7.3, ventile=False, etrier="ATE", pistons=2)]),
    # ───────────── Škoda Octavia III (5E) ─────────────
    (SKODA, r"^Octavia$", {"5E"}, None, r"^RS 2\.0 TSI",
     [D(340, 30, 27, etrier="TRW", pistons=1)],
     [D(310, 22, 20, etrier="TRW", pistons=1)]),
    (SKODA, r"^Octavia$", {"5E"}, None, r"^(RS )?2\.0 TDI",
     [D(288, 25)],
     [D(272, 10, 8, ventile=False), D(253, 10, ventile=False, rem="Selon version")]),
    (SKODA, r"^Octavia$", {"5E"}, None, r"^1\.6 TDI",
     [D(276, 24, 21), D(312, 25, 22, rem="Selon option")],
     [D(272, 10, 8, ventile=False)]),

    # ───────────── Opel Corsa ─────────────
    (OPEL, r"^Corsa$", {"Corsa E"}, None, r"^(1\.2 |1\.4 |1\.0 Turbo)",
     [D(257, None, 20), D(284, rem="Selon version")],
     [T(228.5, 230), D(None, None, 8, ventile=False, rem="Disques AR selon version")]),
    (OPEL, r"^Corsa$", {"Corsa D"}, None, r"^(1\.2 |1\.3 CDTI)",
     [D(257, 22, 20), D(284, rem="Selon version")],
     [T(203.2, 204.7), T(228.5, rem="Selon version")]),
    (OPEL, r"^Corsa$", {"Corsa C"}, None, r"^1\.0 ",
     [D(240, 11, 8, ventile=False)],
     [T(200, 201)]),

    # ───────────── Toyota Yaris ─────────────
    (TOYOTA, r"^Yaris$", {"XP130"}, None, r"^GRMN",
     [],
     [D(278, 9, 7, ventile=False)]),
    (TOYOTA, r"^Yaris$", {"XP130"}, None, r"^(1\.0 VVT-i|1\.5 Dual VVT-iE)",
     [D(258, 22, 20)],
     []),
    (TOYOTA, r"^Yaris$", {"XP90"}, None, r"^1\.0 VVT-i",
     [D(255, 22, 19)],
     []),
    (TOYOTA, r"^Yaris$", {"XP10"}, None, r"^1\.3 VVT-i",
     [D(235, 18, 16, etrier="Aisin", pistons=1)],
     []),
    (TOYOTA, r"^Yaris$", {"XP210"}, None, r"^1\.5 Hybrid",
     [],
     [D(274, ventile=False)]),

    # ───────────── BMW Série 3 (compléments) ─────────────
    (BMW, r"^S[ée]rie 3$", {"G20"}, None, r"^318i",
     [D(294, 22, 20.4, etrier="CBI", pistons=1)],
     [D(None, etrier="Mando", pistons=1, rem="Frein de stationnement électrique")]),

    # ───────────── Mercedes-Benz Classe A ─────────────
    (MERCEDES, r"^Classe A$", {"W177"}, None, r"^A (180|200) d",
     [],
     [D(276, 11, ventile=False)]),
    (MERCEDES, r"^Classe A$", {"W176"}, None, r"^A 250",
     [D(295, 28, 26)],
     []),
    (MERCEDES, r"^Classe A$", {"W169"}, {"2"}, r"^A 180 116",
     [D(276, 22, 19.4)],
     []),
    # ───────────── Volkswagen Polo ─────────────
    (VW, r"^Polo$", {"AW"}, None, r"^GTI",
     [],
     [D(272, ventile=False)]),
    (VW, r"^Polo$", {"AW"}, None, r"^1\.0 TSI",
     [D(312, 25, 22.4, rem="Selon version (fiche revendeur Brembo 09.D766.11)")],
     []),
    (VW, r"^Polo$", {"6N"}, {"2"}, r"^1\.0 50",
     [D(239, 18, 16), D(256, 20, 18, rem="Selon version")],
     [T(200, 201)]),

    # ───────────── Peugeot 208 II / 2008 ─────────────
    (PEUGEOT, r"^(208|2008)$", {"P21", "P24"}, None, r"(PureTech|BlueHDi)",
     [D(None, 26, 24.5, rem="Fiche revendeur Brembo 09.9935")],
     []),
    (PEUGEOT, r"^2008$", {"A94"}, {"1"}, r"^1\.4 HDi",
     [D(266, None, 20)],
     []),

    # ───────────── Renault Scénic ─────────────
    (RENAULT, r"^Sc[ée]nic$", {"JFA"}, None, r"^1\.2 TCe 130",
     [D(320, 28, 25.4)],
     []),
    (RENAULT, r"^Sc[ée]nic$", {"JZ"}, {"2"}, r"^1\.2 TCe",
     [D(296, 26, 23.4)],
     []),

    # ───────────── Ford Fiesta ─────────────
    (FORD, r"^Fiesta$", {"Mk7"}, None, r"^ST",
     [D(278, 23, 21)],
     [D(253, 12, 10, ventile=False)]),
    (FORD, r"^Fiesta$", {"Mk7"}, None, r"^(1\.0 EcoBoost|1\.1 |1\.5 TDCi)",
     [],
     [D(253, 12, 10, ventile=False, rem="Disques AR selon version"),
      T(203, rem="Tambours selon version")]),
    (FORD, r"^Fiesta$", {"Mk6"}, None, r"^(1\.25|1\.4 TDCi)",
     [D(258, 23, 21)],
     [T(200.1, 201.5)]),

    # ───────────── BMW Série 1 ─────────────
    (BMW, r"^S[ée]rie 1$", {"F20"}, None, r"^M14",
     [D(340, 30, 28.4)],
     [D(345, 24, 22.4)]),
    (BMW, r"^S[ée]rie 1$", {"F20"}, None, r"^125d",
     [D(312, 24, 22.6, rem="Freins standard"), D(340, 30, 28.4, rem="Freins M Sport")],
     [D(345, 24, 22.4)]),
    (BMW, r"^S[ée]rie 1$", {"F20"}, {"1"}, r"^120d",
     [D(300, 22, 20.4)],
     []),
    (BMW, r"^S[ée]rie 1$", {"F40"}, None, r"^118d",
     [D(307, 24, 22.4)],
     []),
    (BMW, r"^S[ée]rie 1$", {"E87"}, {"2"}, r"^118d",
     [D(None, None, 20.4, etrier="TRW", pistons=1, rem="Freins standard"),
      D(338, 26, 24.4, rem="Freins Performance")],
     []),
]

_COMPILEES = None


def _compiler():
    global _COMPILEES
    if _COMPILEES is None:
        _COMPILEES = [
            (frozenset(m.casefold() for m in marques), re.compile(rm, re.I), gens, phases,
             re.compile(rv, re.I) if rv else None, av, ar)
            for marques, rm, gens, phases, rv, av, ar in REGLES
        ]
    return _COMPILEES


def freins_pour(marque, modele, generation, phase, variante):
    """Retourne (systèmes AV, systèmes AR) de la première règle correspondante, ou None."""
    marque = (marque or "").strip().casefold()
    for marques, rm, gens, phases, rv, av, ar in _compiler():
        if marque not in marques or not rm.search(modele or ""):
            continue
        if gens is not None and (generation or "") not in gens:
            continue
        if phases is not None and str(phase or "") not in phases:
            continue
        if rv is not None and not rv.search(variante or ""):
            continue
        return av, ar
    return None


def designation(spec, essieu):
    """Libellé court et stable, utilisé comme clé de dédoublonnage."""
    if spec["type_frein"] == "TAMBOUR":
        txt = f"Tambours {essieu}"
        if spec.get("diametre_tambour"):
            txt += f" {spec['diametre_tambour']:g} mm"
        return txt
    txt = f"Disques {essieu} {'ventilés' if spec['type_disques'] == 'VENTILE' else 'pleins'}"
    if spec.get("diametre"):
        txt += f" {spec['diametre']:g}"
        if spec.get("epaisseur"):
            txt += f"×{spec['epaisseur']:g}"
        txt += " mm"
    if spec.get("epaisseur_min") and not spec.get("epaisseur"):
        txt += f" (mini {spec['epaisseur_min']:g} mm)"
    if spec.get("nombre_pistons"):
        txt += f" – étrier {spec['nombre_pistons']} piston{'s' if spec['nombre_pistons'] > 1 else ''}"
    if spec.get("marque_etrier"):
        txt += f" {spec['marque_etrier']}"
    return txt[:120]
