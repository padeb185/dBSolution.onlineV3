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
OPEL = {"opel", "vauxhall"}
TOYOTA = {"toyota"}
DACIA = {"dacia"}
FIAT = {"fiat"}
AUDI = {"audi"}
CITROEN = {"citroën", "citroen"}
KIA = {"kia"}
SEAT = {"seat"}
NISSAN = {"nissan"}
HYUNDAI = {"hyundai"}
MINI = {"mini"}
VOLVO = {"volvo"}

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
    (VW, r"^Golf$", {"Mk7"}, None, r"^2\.0 TDI 150",
     [D(276, 24, 21, rem="Code PR 1ZF"), D(288, 25, 22, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False)]),
    (VW, r"^Golf$", {"Mk7"}, {"2"}, r"^1\.0 TSI 85",
     [D(276, 24, 21, rem="Code PR 1ZF"), D(288, 25, 22, rem="Selon code PR")],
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
    # ───────────── Dacia ─────────────
    (DACIA, r"^(Sandero|Logan)$", {"B90", "L90"}, None, r"^(1\.2 16V|1\.5 dCi)",
     [D(238, 12, 10.5, ventile=False)],
     [T(203, 204.5)]),
    (DACIA, r"^(Sandero|Logan)$", {"B52", "L52"}, None, r"^(SCe 75|1\.2 16V)",
     [D(238, 12, 10.5, ventile=False), D(258, 22, 19.8, rem="Selon version")],
     []),
    (DACIA, r"^Logan$", {"L52"}, None, r"^1\.5 dCi",
     [D(258, 22, 19.8)],
     [T(228.6, 229.5)]),
    (DACIA, r"^Sandero$", {"BJI"}, {"1"}, r"TCe 90",
     [D(258, 22, 19.8)],
     []),
    (DACIA, r"^Duster$", {"HJD"}, None, r"^TCe 100",
     [D(269, 22.5)],
     [T(228.6, 229.5)]),
    (DACIA, r"^Duster$", {"HSA"}, None, r"^1\.5 dCi",
     [D(280, 24)],
     []),

    # ───────────── Fiat 500 / Panda ─────────────
    (FIAT, r"^500$", {"312"}, None, r"^1\.2 69",
     [D(240, 11, 9.2, ventile=False), D(240, 20, 18.2, rem="Selon version")],
     [T(180, 181.3)]),
    (FIAT, r"^500$", {"312"}, None, r"^(1\.4 16V|0\.9 TwinAir 105)",
     [D(257, 22, 20.2)],
     [T(180, 181.3)]),
    (FIAT, r"^Panda$", {"319"}, None, r"^1\.2 69",
     [D(257, 22, 20.2)],
     [T(203)]),

    # ───────────── Audi A3 ─────────────
    (AUDI, r"^A3$", {"8V"}, {"1"}, r"^1\.6 TDI",
     [D(276, 24, 21), D(288, 25, 22, rem="Selon code PR"), D(312, 25, 22, rem="Selon code PR")],
     []),
    (AUDI, r"^A3$", {"8V"}, None, r"^2\.0 TDI 184",
     [D(288, 25, 22)],
     []),
    (AUDI, r"^A3$", {"8P"}, {"1"}, r"^1\.6 102",
     [D(280, 22, 19)],
     [D(256, 12, 10, ventile=False), D(272, 10, 8, ventile=False, rem="Selon code PR")]),

    # ───────────── Citroën C3 III ─────────────
    (CITROEN, r"^C3$", {"SX"}, None, r"PureTech",
     [D(266, 22, 20), D(283, 26, 24, etrier="Bosch", rem="Selon version")],
     [T(203, rem="Tambours"), D(249, 9, 7, ventile=False, rem="Disques AR selon version")]),
    (CITROEN, r"^C3$", {"SX"}, None, r"BlueHDi",
     [D(266, 22, 20), D(283, 26, 24, etrier="Bosch", rem="Selon version")],
     [T(203.1, 204.4)]),

    # ───────────── Kia Ceed / XCeed ─────────────
    (KIA, r"^XCeed$", None, None, r"^1\.6 T-GDi 204",
     [D(320, 28, 26.4)],
     [D(284, 10, ventile=False)]),
    (KIA, r"^Ceed$", {"CD"}, {"1"}, r"^1\.4 T-GDi",
     [D(288, 25, 22.6)],
     []),
    (KIA, r"^Ceed$", {"JD"}, None, r"^(1\.6 GDI|1\.6 CRDi 128)",
     [D(280, 23)],
     []),
    # ───────────── SEAT Ibiza / Leon ─────────────
    (SEAT, r"^Ibiza$", {"6J"}, {"2"}, r"^1\.2 TSI",
     [D(256, 22, 19)],
     [D(230, 9, 7, ventile=False, rem="Disques AR selon version"), T(200, rem="Tambours selon version")]),
    (SEAT, r"^Ibiza$", {"6J"}, {"2"}, r"^1\.0 MPI",
     [D(256, 22, 19, rem="Selon code PR"), D(288, 25, 22, rem="Selon code PR")],
     [D(230, 9, 7, ventile=False, rem="Disques AR selon version"), T(200, rem="Tambours selon version")]),
    (SEAT, r"^Leon$", {"5F"}, None, r"^1\.6 TDI",
     [D(276, 24, 21), D(288, 25, 22, rem="Selon code PR"), D(312, 25, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False), D(253, 10, ventile=False, rem="Selon version")]),
    (SEAT, r"^Leon$", {"5F"}, None, r"^1\.8 TSI",
     [D(288, 25, 22)],
     [D(272, 10, ventile=False), D(255, ventile=False, rem="Selon code PR")]),
    (SEAT, r"^Leon$", {"1P"}, {"2"}, r"^1\.6 TDI",
     [D(280, 22, 19)],
     []),

    # ───────────── Nissan Qashqai ─────────────
    (NISSAN, r"^Qashqai$", {"J11"}, None, r"(DIG-T|dCi)",
     [D(None, 26, 24, rem="Fiche revendeur Brembo 09.C545.11")],
     []),
    (NISSAN, r"^Qashqai$", {"J10"}, None, r"^1\.6 1",
     [D(296, 26, 24)],
     []),

    # ───────────── Hyundai i30 ─────────────
    (HYUNDAI, r"^i30$", {"GD"}, None, r"^1\.6 GDI",
     [D(300, 28, 26.4)],
     [D(262, 10, 8.4, ventile=False)]),
    (HYUNDAI, r"^i30$", {"GD"}, None, r"^1\.4 100",
     [D(280, 23, 21.4, rem="Jantes 15 pouces"), D(300, 28, 26.4, rem="Jantes 16 pouces")],
     [D(262, 10, 8.4, ventile=False)]),
    (HYUNDAI, r"^i30$", {"FD"}, None, r"^1\.4 109",
     [D(280, 26, 24.4, etrier="Mobis", pistons=1)],
     [D(None, etrier="Mobis", pistons=1)]),

    # ───────────── Audi A4 B8 ─────────────
    (AUDI, r"^A4$", {"B8"}, None, r"^2\.0 TDI",
     [D(None, 30, rem="Fiche revendeur ATE 24.0130-0221")],
     [D(300, ventile=False, rem="Fiche revendeur Brembo 08.A759")]),

    # ───────────── Mini (F56) ─────────────
    (MINI, r"^Cooper$", {"F56"}, None, r"^John Cooper Works",
     [D(335, 30)],
     []),
    (MINI, r"^Cooper$", {"F56"}, None, r"^Cooper S 2\.0",
     [D(294, 22, 20.4)],
     [D(259, 10, 8.4, ventile=False)]),
    (MINI, r"^Cooper$", {"F56"}, None, r"^Cooper (1\.5|D 1\.5)",
     [D(280, 22, 20.4, etrier="TRW", pistons=1)],
     [D(259, 10, 8.4, ventile=False, etrier="Mando", pistons=1)]),
    # ───────────── Opel Astra J ─────────────
    (OPEL, r"^Astra$", {"Astra J", "Astra Mk6 (J)"}, None, r"^2\.0 CDTI",
     [D(276, 26, 23, rem="Jantes 15 pouces"), D(300, 26, 23, rem="Jantes 16 pouces"),
      D(321, 30, 27, rem="Jantes 17 pouces")],
     [D(268, 12, 10, ventile=False)]),
    (OPEL, r"^Astra$", {"Astra J", "Astra Mk6 (J)"}, None, r"^1\.6 115",
     [D(276, 26, 23, rem="Jantes 15 pouces"), D(300, 26, 23, rem="Jantes 16 pouces"),
      D(321, 30, 27, rem="Jantes 17 pouces")],
     [D(292, 12, 10, ventile=False), D(315, 23, 20, rem="Selon version")]),
    (OPEL, r"^Astra$", {"Astra J", "Astra Mk6 (J)"}, None, r"^1\.4 100",
     [D(276, 26, 23, etrier="Bosch", pistons=1, rem="Jantes 15 pouces"),
      D(300, 26, 23, rem="Jantes 16 pouces"), D(321, 30, 27, rem="Jantes 17 pouces")],
     []),

    # ───────────── Peugeot 206 / 206+ / 207 ─────────────
    (PEUGEOT, r"^206$", {"206"}, None, r"^(1\.1 60|1\.4 75)",
     [D(247, 13, 11, ventile=False, etrier="Bosch", pistons=1)],
     [T(180, 181)]),
    (PEUGEOT, r"^206$", {"206"}, None, r"^1\.4 16v",
     [D(266, 22, 20)],
     [T(203.1, 204.4), D(247, 8, 6, ventile=False, rem="Disques AR selon version")]),
    (PEUGEOT, r"^206$", {"206"}, {"1"}, r"^2\.0 S16",
     [D(266, 20.5, 18.6)],
     []),
    (PEUGEOT, r"^206$", {"206+"}, None, r"^1\.4 HDi",
     [D(247, 13, ventile=False), D(None, 20.4, 18.5, rem="Version Allemagne")],
     []),
    (PEUGEOT, r"^207$", {"A7"}, None, r"^1\.6 HDi",
     [D(266, 22, 20)],
     [T(228.7, 230.6), D(None, None, 7, ventile=False, rem="Disques AR selon version")]),
    (PEUGEOT, r"^207$", {"A7"}, {"2"}, r"^(1\.4 HDi|1\.4 VTi)",
     [D(266, 22, 20)],
     [T(228.7, 230.6)]),

    # ───────────── VW Tiguan I (5N) ─────────────
    (VW, r"^Tiguan$", {"5N"}, None, r"^2\.0 TDI",
     [D(312, 25, 22, etrier="ATE", pistons=1)],
     [D(282, 12, 10, ventile=False)]),
    (VW, r"^Tiguan$", {"5N"}, {"1"}, r"^2\.0 TSI 200",
     [D(312, 25, 22)],
     []),

    # ───────────── Ford Kuga ─────────────
    (FORD, r"^Kuga$", {"C520"}, None, r"^2\.0 TDCi",
     [D(320, 25, 23)],
     [D(316, 11, 9.5, ventile=False, rem="Frein de stationnement électrique"),
      D(None, None, 9, ventile=False, rem="Frein de stationnement manuel")]),
    (FORD, r"^Kuga$", {"C394"}, None, r"^2\.0 TDCi",
     [D(300, 25, 23)],
     []),

    # ───────────── Volvo V40 (2012-2019) ─────────────
    (VOLVO, r"^V40$", {"P1-V40"}, None, r"^T3 152",
     [D(278, 25, 23)],
     []),
    (VOLVO, r"^V40$", {"P1-V40"}, None, r"^(D2|D3|D4|T2)",
     [D(278, 25, rem="Fiche revendeur (disque ventilé 278×25)")],
     []),

    # ───────────── Renault Kangoo ─────────────
    (RENAULT, r"^Kangoo$", {"KW"}, None, r"^1\.5 dCi (105|110)",
     [D(258, 22, 19.8, rem="Jantes 14 pouces"), D(280, 24, 21.8, rem="Jantes 15/16 pouces")],
     [D(274, 11, ventile=False, rem="Disques AR selon version")]),
    (RENAULT, r"^Kangoo$", {"KC"}, {"2"}, r"^1\.5 dCi",
     [D(259, 20.6, 17.7, etrier="Bosch", pistons=1), D(238, 20, 17.7, rem="Selon version")],
     [T(228), T(203, rem="Selon version")]),
    # ───────────── VW Golf VI / Passat B8 ─────────────
    (VW, r"^Golf$", {"Mk6"}, None, r"^2\.0 TDI 140",
     [D(280, 22, 19)],
     [D(256, 12, ventile=False), D(None, None, 8, ventile=False, rem="Selon code PR")]),
    (VW, r"^Passat$", {"B8"}, {"1"}, r"^2\.0 TSI 220",
     [D(312, 25, 22)],
     [D(300, ventile=False, rem="Avec frein de stationnement électrique (fiche revendeur)")]),

    # ───────────── Škoda Fabia III ─────────────
    (SKODA, r"^Fabia$", {"NJ"}, None, r"^1\.0 TSI",
     [D(256, 22, 19, rem="Code PR 1ZG"), D(288, 25, 22, rem="Selon code PR")],
     [T(200, 201.5)]),

    # ───────────── Toyota Corolla ─────────────
    (TOYOTA, r"^Corolla$", {"E170"}, None, r"^1\.6 Valvematic",
     [D(275, 22, 19)],
     [D(259, 9, 7.5, ventile=False), D(270, 10, 8, ventile=False, rem="Selon version")]),
    (TOYOTA, r"^Corolla$", {"E150"}, None, r"^2\.0 D-4D",
     [D(295, 26)],
     []),
    (TOYOTA, r"^Corolla$", {"E120"}, None, r"^2\.0 D-4D 116",
     [D(275, 25, 23)],
     []),
    (TOYOTA, r"^Corolla$", {"E120"}, {"1"}, r"^1\.8 TS",
     [D(255, 25, 23)],
     []),

    # ───────────── Peugeot 508 I ─────────────
    (PEUGEOT, r"^508$", {"W2"}, None, r"^GT 2\.0 BlueHDi 180",
     [D(340, etrier="ATE", pistons=1)],
     [D(290, 12, 10, ventile=False)]),
    (PEUGEOT, r"^508$", {"W2"}, None, r"^(1\.6 e-HDi|1\.6 BlueHDi|2\.0 HDi|2\.0 BlueHDi)",
     [D(283, 26, 24, etrier="TRW", rem="Système TRW"), D(304, 28, 26, etrier="ATE", rem="Système ATE")],
     [D(290, 12, 10, ventile=False)]),

    # ───────────── Citroën C4 Picasso ─────────────
    (CITROEN, r"^C4 Picasso$", {"B78"}, None, r"(BlueHDi|e-HDi)",
     [D(283, 26, 24), D(304, 28, 26, etrier="ATE", rem="Système ATE")],
     [D(268, ventile=False), D(290, 12, 10, ventile=False, rem="Selon version")]),
    (CITROEN, r"^C4 Picasso$", {"U"}, None, r"^1\.6 HDi 110",
     [D(283, 26)],
     []),
    # ───────────── BMW Série 5 F10 ─────────────
    (BMW, r"^S[ée]rie 5$", {"F10"}, {"1"}, r"^520d",
     [D(330, 24, 22.4)],
     [D(330, 20, 18.4)]),
    (BMW, r"^S[ée]rie 5$", {"F10"}, None, r"^(520i|528i)",
     [D(348, 30, 28.4), D(348, 36, 34.4, rem="Pack sport")],
     [D(330, 20, 18.4, etrier="TRW", pistons=1)]),

    # ───────────── Mercedes Classe E ─────────────
    (MERCEDES, r"^Classe E$", {"W212"}, None, r"^E 500",
     [D(360, 36, 34)],
     [D(320, 24, 21.4, etrier="ATE", pistons=1)]),
    (MERCEDES, r"^Classe E$", {"W212"}, None, r"^E 220 CDI",
     [D(295, 28), D(322, 32, rem="Pack sport")],
     [D(300, 10, 8.3, ventile=False)]),
    (MERCEDES, r"^Classe E$", {"W211"}, None, r"^E 220 CDI",
     [D(295, 28, 25.4)],
     []),

    # ───────────── Audi A6 C7 ─────────────
    (AUDI, r"^A6$", {"C7"}, {"2"}, r"^(2\.0 TDI 190|3\.0 TDI 218)",
     [D(320, 30, 28, etrier="TRW", pistons=1, rem="Code PR 1LA"),
      D(345, etrier="TRW", pistons=1, rem="Code PR 1LJ")],
     [D(None, None, 20, etrier="TRW", pistons=1, rem="Disque ventilé, code PR 1KY")]),

    # ───────────── Opel Insignia A ─────────────
    (OPEL, r"^Insignia$", {"Insignia A"}, None, r"CDTI",
     [D(296, 30, rem="Jantes 16 pouces"), D(321, 30, 27, rem="Jantes 17 pouces"),
      D(337, 30, 27, rem="Jantes 18 pouces")],
     [D(292, 12, 10.5, ventile=False, rem="Jantes 16 pouces"),
      D(315, 23, etrier="TRW", pistons=1, rem="Jantes 17/18 pouces")]),

    # ───────────── Ford Mondeo ─────────────
    (FORD, r"^Mondeo$", {"CD345"}, None, r"^2\.0 TDCi",
     [D(300, 28, 26, etrier="ATE", pistons=1)],
     [D(302, 11, 9, ventile=False)]),
    (FORD, r"^Mondeo$", {"CD391"}, None, r"^2\.0 TDCi",
     [D(300, 28, 26.5, etrier="ATE", pistons=1)],
     [D(302, 11, 9.5, ventile=False, etrier="ATE", pistons=1)]),

    # ───────────── Hyundai Tucson (TL) ─────────────
    (HYUNDAI, r"^Tucson$", {"TL"}, None, r"^1\.6 GDI",
     [D(305, 25)],
     []),
    # ───────────── BMW X1 / X3 ─────────────
    (BMW, r"^X1$", {"F48"}, None, r"^sDrive18[id]",
     [D(307, 24, 22.4)],
     []),
    (BMW, r"^X1$", {"E84"}, {"2"}, r"^xDrive20d",
     [D(312, 24, 22.4, rem="Fiche Brembo sDrive 20d")],
     []),
    (BMW, r"^X3$", {"F25"}, None, r"(xDrive20|xDrive30d|xDrive35|sDrive18d)",
     [D(328, 28, 26.4, etrier="Bosch", pistons=1)],
     [D(330, 20, 18.4, etrier="TRW", pistons=1)]),

    # ───────────── Mercedes GLC (X253) ─────────────
    (MERCEDES, r"^GLC$", {"X253"}, None, r"^GLC (250|300) 2",
     [D(342, 32, 29.4)],
     []),

    # ───────────── Volvo XC60 I ─────────────
    (VOLVO, r"^XC60$", {"P3"}, None, r"^D5",
     [D(328, 30, 28)],
     [D(302, 22, rem="Fiche revendeur")]),
    (VOLVO, r"^XC60$", {"P3"}, {"2"}, r"^D4",
     [D(324, 28, 26)],
     [D(302, 22, rem="Fiche revendeur")]),

    # ───────────── Renault Talisman / Scénic III ─────────────
    (RENAULT, r"^Talisman$", {"L2M"}, None, r"^GT 1\.6 TCe 200",
     [D(320, 28, 25.4, etrier="Akebono")],
     []),
    (RENAULT, r"^Talisman$", {"L2M"}, None, r"^1\.6 TCe 150",
     [D(296, 26, 23.4, etrier="Akebono", pistons=1)],
     [D(290, ventile=False, etrier="TRW", pistons=1, rem="Frein de stationnement électrique")]),
    (RENAULT, r"^Sc[ée]nic$", {"JZ"}, {"2"}, r"^1\.6 dCi",
     [D(296, 26, 23.4)],
     []),

    # ───────────── Audi A4 B9 / Q5 ─────────────
    (AUDI, r"^A4$", {"B9"}, {"1"}, r"^(1\.4 TFSI|2\.0 TDI)",
     [D(314, 25, 23)],
     [D(300, 12, ventile=False, rem="Selon code PR"), D(None, None, 20, rem="Disque ventilé selon code PR")]),
    (AUDI, r"^Q5$", {"8R"}, None, r"^2\.0 TDI",
     [D(320, 30, 28)],
     [D(300, 12, 10, ventile=False)]),
    # ───────────── Nissan Juke (F15) ─────────────
    (NISSAN, r"^Juke$", {"F15"}, None, r"^1\.5 dCi",
     [D(280, 24, 22, etrier="Nissan", pistons=1)],
     [D(292, 9, 8, ventile=False, etrier="Akebono", pistons=1)]),
    (NISSAN, r"^Juke$", {"F15"}, None, r"^1\.6 DIG-T",
     [D(296, 26, 24, etrier="Nissan", pistons=1), D(320, 28, 26, rem="Nismo RS")],
     [D(292, 9, 8, ventile=False)]),

    # ───────────── Toyota RAV4 ─────────────
    (TOYOTA, r"^RAV ?4$", {"XA40"}, None, r"(Valvematic|D-4D|Hybrid)",
     [D(296, 28, 25)],
     [D(281, 12, 10.5, ventile=False)]),
    (TOYOTA, r"^RAV ?4$", {"XA50"}, None, r"^2\.5 Hybrid",
     [D(305, 28, 25)],
     []),

    # ───────────── Škoda Superb III / VW Touran ─────────────
    (SKODA, r"^Superb$", {"3V"}, None, r"^2\.0 TDI (150|190)",
     [D(312, 25, 22, etrier="TRW", pistons=1, rem="Code PR 1ZA"),
      D(340, 30, 27, etrier="TRW", pistons=1, rem="Code PR 1LA")],
     [D(310, 22, 20, etrier="ATE", pistons=1, rem="Code PR 1KZ"),
      D(300, 12, 10, ventile=False, rem="Selon code PR")]),
    (VW, r"^Touran$", {"5T"}, None, r"^(1\.2 TSI|1\.4 TSI|1\.6 TDI)",
     [D(312, 25, 22, etrier="TRW", pistons=1)],
     [D(272, 10, 8, ventile=False), D(300, 12, 10, ventile=False, rem="Code PR 1KU")]),
    (VW, r"^Touran$", {"1T"}, None, r"^2\.0 TDI 170",
     [D(288, 25, rem="Selon code PR"), D(312, 25, rem="Selon code PR")],
     [D(None, None, 10, ventile=False)]),
    # --- Lot : Fiat Tipo/Bravo/Punto, Renault Arkana, Citroën C4 I ---
    (FIAT, r"^Tipo$", {"356"}, {"1"}, r"^1\.4 T-Jet 120",
     [D(281, 26, 24.2)], [D(251, ventile=False)]),
    (FIAT, r"^Bravo$", {"198"}, None, r"^1\.6 Multijet",
     [D(284, 22, 20.2)], [D(251, 10, ventile=False)]),
    (FIAT, r"^(Grande )?Punto$", {"199"}, None, r"^1\.3 Multijet",
     [D(257, 22, 20)],
     [T(228.5, 230, rem="Selon équipement"), D(264, 10, 8, ventile=False, rem="Selon équipement (version freins AR à disque)")]),
    (RENAULT, r"^Arkana$", {"LJL"}, None, r"^1\.3 TCe",
     [D(280, 24, 22, rem="Fiche revendeur (Textar)")],
     [D(None, 8, 7, ventile=False, rem="Fiche revendeur (Textar) – diamètre non communiqué")]),
    (CITROEN, r"^C4$", {"L"}, {"1"}, r"^1\.6 HDi",
     [D(266, 22, 20)], []),

    # --- Lot : Skoda Octavia III (compléments), Peugeot 3008 I / II ---
    (SKODA, r"^Octavia$", {"5E"}, None, r"^(1\.[0-8] TSI|1\.6 TDI|2\.0 TDI 1)",
     [D(276, 24, rem="Selon code PR"), D(288, 25, 22, rem="Selon code PR (1ZE)"), D(312, 25, 22, rem="Selon code PR (1ZA/1ZB)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD)"), D(272, 10, 8, ventile=False, rem="Selon code PR (1KS/1KT)")]),
    (PEUGEOT, r"^3008$", {"T84"}, None, r"^(2\.0 (Blue)?HDi|1\.6 THP)",
     [D(302, 26, 24, rem="Fiche revendeur")],
     [D(268, 12, 10.5, ventile=False, rem="Fiche revendeur")]),
    (PEUGEOT, r"^3008$", {"T84"}, None, r"^1\.6 (VTi|HDi|e-HDi|BlueHDi)",
     [], [D(268, 12, 10.5, ventile=False, rem="Fiche revendeur")]),
    # Plateforme EMP2 SUV : 3008 II / 5008 II / C5 Aircross / Grandland X (hors Hybrid4/AWD)
    (PEUGEOT | CITROEN | OPEL | {"vauxhall"}, r"^(3008|5008|C5 Aircross|Grandland)$", {"P84", "P87", "C84", "Grandland X"}, None,
     r"^(?!(e-|ë-|Electric|.*Hybrid4)).*(PureTech|THP|BlueHDi|Turbo|D 1|Hybrid 1|Hybrid 225)",
     [D(304, 28, 26, rem="Fiche revendeur (réf. Brembo 09.C133.11)")],
     [D(290, 12, 10, ventile=False, rem="Fiche revendeur (réf. Bosch 0 986 479 C25)")]),
    # Dacia Duster II (HJD) : disques AV selon date de production, tambours AR
    (DACIA, r"^Duster$", {"HJD"}, None, r"(SCe|TCe|dCi)",
     [D(269, 22.5, 20.5, rem="Avant 12/2020"), D(280, 24, 21.8, rem="À partir de 12/2020")],
     [T(228.6, 229.5)]),

    # --- Lot MQB / PQ25 / G30 (catalogue Brembo, selon code PR) ---
    (VW, r"^Golf$", {"Mk7"}, None, r"^(?!R |e-Golf)",
     [D(276, 24, 21, rem="Selon code PR (1ZF)"), D(288, 25, 22, rem="Selon code PR (1ZE/1ZP)"),
      D(312, 25, 22, rem="Selon code PR (1ZA/1ZB/1ZD/1LV)"), D(340, 30, 27, rem="Selon code PR (1LM, GTI Performance)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD)"), D(272, 10, 8, ventile=False, rem="Selon code PR (1KS/1KT)"),
      D(300, 12, 10, ventile=False, rem="Selon code PR (1KV)"), D(310, 22, 20, rem="Selon code PR (1KJ)")]),
    (VW, r"^Tiguan$", {"AD1"}, None, None,
     [D(312, 25, 22, rem="Selon code PR (1ZA/1ZD)"), D(314, 30, 27, rem="Selon code PR (1LW)"),
      D(340, 30, 27, rem="Selon code PR (1LA)")],
     [D(300, 12, 10, ventile=False, rem="Selon code PR (1KU/2EM)"), D(310, 22, 20, rem="Selon code PR (1KZ/2ER)")]),
    (VW, r"^Passat$", {"B8"}, None, None,
     [D(312, 25, 22, rem="Selon code PR"), D(340, 30, 27, rem="Selon code PR (1LA)")],
     [D(300, 12, 10, ventile=False, rem="Selon code PR (1KU/2EA)"), D(310, 22, 20, rem="Selon code PR (1KZ)")]),
    (SEAT | VW | SKODA | AUDI, r"^(Ibiza|Polo|Fabia|Rapid|Toledo|A1)$", {"6J", "6R", "6C", "NJ", "NH", "8X"}, None, r"^(?!Cupra|FR|GTI|RS|S1|WRC|R WRC|Monte)",
     [D(256, 22, 19, rem="Selon code PR (1LQ/1LR)"), D(288, 25, 22, rem="Selon code PR (1ZC/1ZD)")],
     [D(230, 9, 7, ventile=False, rem="Selon code PR (1KK/1KT)"), T(200, 201.5, rem="Selon code PR (1KM)")]),
    (BMW, r"^S[ée]rie 5$", {"G30"}, None, r"^(518d|520d|520i|525d)",
     [D(330, 24, 22.4, rem="Freinage standard"), D(348, 36, 34.4, rem="Freins M Sport")],
     [D(330, 20, 18.4, rem="Freinage standard")]),

    (SEAT, r"^Leon$", {"5F"}, None, r"^(?!Cupra)",
     [D(276, 24, 21, rem="Selon code PR (1ZF/1ZH)"), D(288, 25, 22, rem="Selon code PR (1ZE/1ZJ)"),
      D(312, 25, 22, rem="Selon code PR (1ZA)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD)"), D(272, 10, 8, ventile=False, rem="Selon code PR (1KE/1KS/0N4/2EJ)")]),
    (SKODA, r"^Yeti$", {"5L"}, None, None,
     [D(280, 22, 19, rem="Selon code PR (1ZF/1ZM)"), D(312, 25, rem="Selon version (fiche revendeur)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KS)")]),
    (SKODA, r"^Superb$", {"3T"}, None, r"^(?!3\.6)",
     [D(312, 25, 22, rem="Codes PR 1LJ/1ZA/1ZE")],
     [D(272, 10, ventile=False, rem="Selon code PR")]),
    (MERCEDES, r"^Classe E$", {"W212"}, None, r"^E (200|220|250)",
     [D(295, 28, 25.4, rem="Sans pack sport"), D(322, 32, rem="Avec pack sport")],
     [D(300, 10, 8.3, ventile=False)]),

    (VW, r"^(Golf|Scirocco|Jetta)$", {"Mk6", "13", "16"}, None, r"^(?!R )",
     [D(280, 22, 19, rem="Selon code PR (1ZF/1ZM)"), D(288, 25, 22, rem="Selon code PR (1ZE/1ZP)"),
      D(312, 25, 22, rem="Selon code PR"), D(345, 30, 27, rem="Selon code PR (1ZK, Golf R)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD/1KQ)"), D(256, 12, 10, ventile=False, rem="Selon code PR (1KE/1KF)"),
      D(272, 10, 8, ventile=False, rem="Selon code PR (1KS/1KT)"), D(282, 12, 10, ventile=False, rem="Selon code PR (1KC/1KV/1KY/1KZ)"),
      D(310, 22, 20, rem="Selon code PR (1KW)")]),
    (FORD, r"^Focus$", {"C519"}, None, r"^(?!ST)",
     [D(282, 27, 25)],
     [D(271, 11, ventile=False, rem="Fiche revendeur")]),
    (FORD, r"^Focus$", {"C519"}, None, r"^ST",
     [], [D(302, 11, 9, ventile=False)]),
    (OPEL, r"^Astra$", {"Astra K", "Astra Mk7 (K)"}, None, None,
     [D(276, 26, 23, rem="Selon version"), D(300, 26, rem="Selon version")], []),

    (BMW, r"^S[ée]rie 3$", {"E90"}, None, r"^(31[68]|32[05])",
     [D(292, 22, 20.4, rem="Selon motorisation/équipement"), D(300, 24, 22.4, rem="Selon motorisation/équipement"),
      D(312, 24, 22.4, rem="Selon motorisation/équipement")],
     [D(300, 20, 18.4, rem="Selon motorisation/équipement"), D(300, None, 8.9, ventile=False, rem="Selon motorisation/équipement"),
      D(324, 22, 20.4, rem="Avec pack sport")]),
    (VW, r"^(Golf|Jetta|Eos|Caddy)$", {"Mk5", "1K2", "1F", "2K"}, None, r"^(?!R32|3\.2|V6)",
     [D(280, 22, 19, rem="Selon code PR (1ZF/1ZM)"), D(288, 25, 22, rem="Selon code PR (1ZE/1ZP)"),
      D(312, 25, 22, rem="Selon code PR (1LJ/1LL, GTI)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD/1KQ)"), D(256, 12, 10, ventile=False, rem="Selon code PR (1KE/1KF)"),
      D(282, 12, 10, ventile=False, rem="Selon code PR (1KV/1KY/1KZ)")]),
    (MINI, r"^Cooper$", {"R56"}, None, r"^John Cooper Works",
     [D(316, 22, 20.4)], [D(280, 10, 8.4, ventile=False)]),
    (MINI, r"^Cooper$", {"R56"}, None, r"^(One|Cooper)",
     [D(280, 22, 20.4, rem="Sans pack sport"), D(294, 22, 20.4, rem="Avec pack sport / Cooper S")],
     [D(259, 10, 8.4, ventile=False, rem="Selon équipement"), D(280, 10, 8.4, ventile=False, rem="Selon équipement")]),
    (MERCEDES, r"^Classe C$", {"W205"}, None, r"^C (160|180|200|220|250)",
     [D(305, 28, 25.4, rem="Selon version"), D(318, 30, 27.4, rem="Selon version")], []),
    (MERCEDES, r"^Classe C$", {"W205"}, None, r"^C 300 (245|258)",
     [D(330, 32, 29.4)], []),

    (SEAT, r"^(Leon|Altea|Toledo)$", {"1P", "5P"}, None, r"^(?!Cupra)",
     [D(280, 22, 19, rem="Selon code PR (1ZF/1ZM)"), D(288, 25, 22, rem="Selon code PR (1ZE)"),
      D(312, 25, 22, rem="Selon code PR (1LJ/1ZA)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD/1KS/1KT)"), D(282, 12, 10, ventile=False, rem="Selon code PR (1KY/1KZ)")]),

    # --- Lot PQ35 complémentaire (Brembo, selon code PR) ---
    (SKODA, r"^Octavia$", {"1Z"}, None, None,
     [D(280, 22, 19, rem="Selon code PR (1ZF/1ZM)"), D(288, 25, 22, rem="Selon code PR (1ZE)"),
      D(312, 25, 22, rem="Selon code PR (1LL/1LP/1ZB)")],
     [D(256, 12, 10, ventile=False, rem="Selon code PR (1KE/1KF)"), D(272, 10, 8, ventile=False, rem="Selon code PR (1KS/1KT)"),
      D(282, 12, 10, ventile=False, rem="Selon code PR"), D(286, 12, ventile=False, rem="Selon code PR (1KP)")]),
    (VW, r"^Touran$", {"1T"}, None, None,
     [D(288, 25, 22, rem="Selon code PR (1ZE/1ZP)"), D(312, 25, 22, rem="Selon code PR (1LJ/1ZA/1ZD)")],
     [D(256, 12, 10, ventile=False, rem="Selon code PR (1KE/1KF)"), D(272, 10, 8, ventile=False, rem="Selon code PR (1KS)"),
      D(282, 12, 10, ventile=False, rem="Selon code PR (1KJ)")]),
    (AUDI, r"^A3$", {"8P"}, None, r"^(?!3\.2|S3|RS3)",
     [D(280, 22, 19, rem="Selon code PR (1ZC/1ZF/1ZM)"), D(288, 25, 22, rem="Selon code PR (1ZE/1ZP)"),
      D(312, 25, 22, rem="Selon code PR (1LJ/1ZA/1ZD)"), D(345, 30, 27, rem="Selon code PR (1LK/1ZK)")],
     [D(253, 10, 8, ventile=False, rem="Selon code PR (1KD/1KQ)"), D(256, 12, 10, ventile=False, rem="Selon code PR"),
      D(272, 10, 8, ventile=False, rem="Selon code PR (1KS)"), D(282, 12, 10, ventile=False, rem="Selon code PR (1KZ)")]),

    # --- Lot BMW (catalogue Brembo) ---
    (BMW, r"^S[ée]rie 1$", {"F20"}, None, r"^1[12]\d",
     [D(300, 22, 20.4, rem="Freinage standard (selon motorisation)"), D(312, 24, 22.4, rem="Freinage standard (selon motorisation)"),
      D(340, 30, 28.4, rem="Freins M Sport")],
     [D(300, 20, 18.4, rem="Sans pack sport (selon motorisation)"), D(345, 24, 22.4, rem="Freins M Performance")]),
    (BMW, r"^S[ée]rie 4$", {"F32"}, None, r"^4(18|20|25|28|30)",
     [D(300, 22, 20.4, rem="Freinage standard (selon motorisation)"), D(312, 24, 22.4, rem="Freinage standard (selon motorisation)"),
      D(340, 30, 28.4, rem="Freins M Sport")], []),
    (BMW, r"^S[ée]rie 5$", {"E60"}, None, r"^5(20|23|25|30)",
     [D(310, 24, 22.4, rem="Selon motorisation/boîte"), D(324, 30, 28.4, rem="Selon motorisation/boîte")],
     [D(320, 20, 18.4)]),
    (BMW, r"^S[ée]rie 5$", {"F10"}, None, r"^5(18|20|23|25|28|30)",
     [D(330, 24, 22.4, rem="Selon motorisation"), D(348, 36, 34.4, rem="Selon motorisation / freins M Sport")],
     [D(330, 20, 18.4)]),

    # --- Lot Mercedes MFA / W204, Renault Mégane III ---
    (MERCEDES, r"^(Classe B|CLA|Classe A|GLA)$", {"W246", "C117", "W176", "X156"}, None, r"^(B|CLA|A|GLA) (16|18|20|22|25)\d(?! e)",
     [D(295, None, 25.4, rem="Fiche revendeur (réf. Brembo 09.B344.41)")],
     [D(276, 9, 7.3, ventile=False, rem="Selon motorisation (fiche revendeur)"),
      D(295, 10, 8.3, ventile=False, rem="Selon motorisation (fiche revendeur)")]),
    (MERCEDES, r"^Classe C$", {"W204"}, None, r"^C (180|200|250)",
     [D(288, 25, 22.4, rem="Sans pack sport (selon motorisation)"), D(295, 28, 25.4, rem="Selon motorisation / pack sport")],
     [D(300, 10, 8.3, ventile=False, rem="Avec pack sport (selon motorisation)"),
      D(None, None, 7.3, ventile=False, rem="Sans pack sport – diamètre non communiqué")]),
    (RENAULT, r"^M[ée]gane$", {"Z"}, None, r"^(1\.[25] |1\.2 TCe|1\.6 16v|1\.9 dCi|2\.0 (16v|dCi))",
     [D(280, 24, 21.8)],
     [D(260, 8, 7, ventile=False, rem="Selon version (disques AR)")]),

    # --- Lot UKL / Mini / Fabia II / C5 III ---
    (BMW, r"^S[ée]rie 2$", {"F45"}, None, r"^21[468]",
     [D(294, 22, 20.4)], [D(280, 10, 8.4, ventile=False)]),
    (BMW, r"^S[ée]rie 2$", {"F45"}, None, r"^220",
     [], [D(280, 10, 8.4, ventile=False, rem="Fiche revendeur (réf. Brembo 08.C352.11)")]),
    (MINI, r"^Countryman$", {"F60"}, None, r"^(One|Cooper)( D)? \d",
     [D(307, 24, rem="Selon version")], []),
    (MINI, r"^Countryman$", {"R60"}, None, r"^(One|Cooper)",
     [D(294, 22, 20.4, rem="Selon version"), D(307, 24, rem="Selon version (fiche revendeur)")],
     [D(280, ventile=False, rem="Fiche revendeur (réf. Brembo 08.B649.11)")]),
    (SKODA, r"^Fabia$", {"5J"}, None, r"^(?!RS)",
     [D(239, 18, 16, rem="Selon code PR (1LB/1LM)"), D(256, 22, 19, rem="Selon code PR (1LQ/1LR/1ZG)")],
     [D(230, 9, 7, ventile=False, rem="Selon code PR (1KT/1KV)"), T(200, 201.5, rem="Selon code PR (1KM)")]),
    (CITROEN, r"^C5$", {"RD"}, None, r"^(2\.0 (HDi|BlueHDi)|2\.0 16v)",
     [D(304, 28, 26, rem="Selon motorisation")], [D(290, 12, 10, ventile=False)]),
    (CITROEN, r"^C5$", {"RD"}, None, r"^(2\.2 HDi 204|2\.7|3\.0)",
     [D(340, 30, 28, rem="Selon motorisation")], [D(290, 12, 10, ventile=False)]),
    (CITROEN, r"^C5$", {"RD"}, None, None,
     [], [D(290, 12, 10, ventile=False, rem="Selon motorisation")]),

    # --- Lot Laguna III / 407 ---
    (RENAULT, r"^Laguna$", {"T"}, None, r"^(?!3\.5)",
     [D(280, 24, 21.8, rem="Selon version"), D(296, 26, 23.4, rem="Sans 4 roues directrices"),
      D(320, 28, 25.4, rem="Avec 4 roues directrices (4Control)")],
     [D(300, 11, 9.5, ventile=False)]),
    (PEUGEOT, r"^407$", {"6D"}, None, r"^2\.0 HDi 1(36|40)",
     [D(304, 28, 26)], []),
    (PEUGEOT, r"^407$", {"6D"}, None, r"^2\.0 HDi 163",
     [D(283, 26, 24)], []),
    (PEUGEOT, r"^407$", {"6D"}, None, r"^(2\.7|3\.0)",
     [D(330, 30, 28, rem="Selon motorisation")], []),
    (PEUGEOT, r"^407$", {"6D"}, None, r"^(1\.6 HDi|1\.8 16v|2\.0 16v)",
     [D(283, 26, rem="Fiche revendeur")], []),

    # --- Lot Classe E W211/W213, Talisman, i30 PD ---
    (MERCEDES, r"^Classe E$", {"W213"}, None, r"^E (200|220)",
     [D(305, 28, 25.4, rem="Freinage standard")],
     [D(300, 22, 19.4, rem="Selon équipement")]),
    (MERCEDES, r"^Classe E$", {"W213"}, None, r"^E (300|350|400|450)",
     [D(342, 32, 29.4, rem="Selon motorisation")], []),
    (MERCEDES, r"^Classe E$", {"W211"}, None, r"^E (200|230|240|270)",
     [D(295, 28, 25.4, rem="Selon motorisation")],
     [D(300, 10, ventile=False, rem="Disque plein (selon version)"), D(300, 22, 19.4, rem="Disque ventilé (selon version)")]),
    (MERCEDES, r"^Classe E$", {"W211"}, None, r"^E (280|320|350)",
     [D(330, 32, 30, rem="Sans pack sport (selon motorisation)")],
     [D(300, 22, 19.4, rem="Selon version")]),
    (RENAULT, r"^Talisman$", {"L2M"}, None, r"^(1\.8 TCe 225|1\.6 dCi 160|2\.0 Blue dCi)",
     [D(320, 28, 25.4, rem="Selon version")], [D(290, ventile=False)]),
    (RENAULT, r"^Talisman$", {"L2M"}, None, None,
     [D(296, 26, 23.4, rem="Selon version"), D(320, 28, 25.4, rem="Selon version")], [D(290, ventile=False)]),
    (HYUNDAI, r"^i30$", {"PD"}, None, r"^(?!1\.4 MPi)",
     [D(288, 25, 22.6, rem="Fiche revendeur (réf. Brembo 09.D624.11)")],
     [D(272, 10, 8, ventile=False, rem="Fiche revendeur (réf. Brembo 08.D627.11)")]),
    (HYUNDAI, r"^i30$", {"PD"}, None, r"^1\.4 MPi",
     [], [D(272, 10, 8, ventile=False, rem="Fiche revendeur (réf. Brembo 08.D627.11)")]),

    # --- Lot Mégane IV, Abarth 500, Giulietta ---
    (RENAULT, r"^M[ée]gane$", {"B9A"}, None, r"^GT ",
     [D(320, 28, 25.4)], [D(290, 11, 9.5, ventile=False)]),
    (RENAULT, r"^M[ée]gane$", {"B9A"}, None, r"^1\.",
     [D(280, 24, 21.8, rem="Selon version"), D(296, 26, 23.4, rem="Selon version (fiche revendeur)")], []),
    ({"abarth"}, r"^500 / 595 / 695$", {"312"}, None, r"(180|190)$",
     [D(305, 28, 26, etrier="Brembo", pistons=4)], [D(240, 11, ventile=False)]),
    ({"abarth"}, r"^500 / 595 / 695$", {"312"}, None, None,
     [D(284, 22, 20.2, rem="Selon version"), D(305, 28, 26, etrier="Brembo", pistons=4, rem="Selon version (option Brembo)")],
     [D(240, 11, ventile=False)]),
    ({"alfa romeo"}, r"^Giulietta$", {"940"}, None, r"^(2\.0 JTDm|Veloce 2\.0|1\.6 JTDm 120|1\.4 MultiAir 150)",
     [D(305, 28, rem="Selon version")], []),

    (SKODA, r"^Superb$", {"3V"}, None, None,
     [D(312, 25, 22, rem="Selon code PR (1ZA)"), D(340, 30, 27, rem="Selon code PR (1LA)")],
     [D(300, 12, 10, ventile=False, rem="Selon code PR (1KU/1KZ, TRW)"), D(310, 22, 20, rem="Selon code PR (1KZ, ATE)")]),

    # --- Lot PSA PF1 (DS3 / C3 II), C4 II, Volvo XC40 / XC60 II ---
    ({"ds automobiles", "ds"} | CITROEN, r"^(DS3|C3)$", {"A55", "SC"}, None, r"^1\.[0-6]",
     [D(266, 22, 20)],
     [T(203, rem="Selon version"), T(228, rem="Selon version")]),
    ({"ds automobiles", "ds"}, r"^DS3$", {"A55"}, None, r"^(Racing|Performance)",
     [D(None, 28, rem="Fiche revendeur – diamètre non communiqué")], []),
    (CITROEN, r"^C4$", {"B7"}, None, None,
     [D(266, 22, 20, rem="Selon version"), D(283, 26, 24, rem="Selon version")],
     [D(249, 9, 7, ventile=False, rem="Selon version (fiche revendeur)"), D(268, 12, ventile=False, rem="Selon version (fiche revendeur)")]),
    (VOLVO, r"^XC40$", {"CMA"}, None, None,
     [D(296, 25, 22, rem="Freins 16 pouces"), D(322, 28, 25.5, rem="Freins 17 pouces"), D(345, 30, 27.5, rem="Freins 18 pouces")],
     [D(280, 12, 9, ventile=False, rem="Selon version"), D(302, 12, ventile=False, rem="Selon version")]),
    (VOLVO, r"^XC60$", {"SPA"}, None, r"^(B4|B5|D4|D5|T5)",
     [D(322, 28, 25.5, rem="Selon version")], []),

    ({"alfa romeo"}, r"^MiTo$", {"955"}, None, r"(QV|155$|170$)",
     [D(305, 28, rem="Fiche revendeur")], [D(251, 10, 9, ventile=False)]),
    ({"alfa romeo"}, r"^MiTo$", {"955"}, None, r"^(1\.4 TB|1\.4 MultiAir 1[34]\d|1\.6 JTDm)",
     [D(281, rem="Fiche revendeur")], [D(251, 10, 9, ventile=False)]),
    ({"alfa romeo"}, r"^MiTo$", {"955"}, None, None,
     [D(257, 22, 20.2)], [D(251, 10, 9, ventile=False)]),

    # === Pas 1000 – lot A : plateformes VAG anciennes, Mercedes W124/W210 ===
    (VW | SEAT | SKODA | AUDI, r"^(Golf|Bora|New Beetle|Octavia|Leon|Toledo|A3)$", {"Mk4", "1J2", "9C", "1U", "1M", "8L"}, None,
     r"^(?!R32|S3|Cupra R|RS|3\.2|V6 4)",
     [D(256, 22, 20, rem="Selon code PR (1LQ/1ZF)"), D(280, 22, 19, rem="Selon code PR (1LR/1LS/1ZM/1ZP)"),
      D(288, 25, 22, rem="Selon code PR (1ZD/1ZE)"), D(312, 25, 23, rem="Selon code PR (1LJ/1ZQ)")],
     [D(230, 9, 7, ventile=False, rem="Selon code PR (1KK/1KS)"), D(256, 22, 20, rem="Selon code PR (1KY)")]),
    (VW | SEAT, r"^(Polo|Ibiza|Cordoba)$", {"6N", "6K"}, None, None,
     [D(239, 12, 10, ventile=False, rem="Selon code PR"), D(239, 18, 16, rem="Selon code PR (1LB/1LM/1ZC)"),
      D(256, 20, 18, rem="Selon code PR (1ZE/1ZK)")],
     [T(200, 201.5, rem="Selon version"), D(230, 9, 7, ventile=False, rem="Selon code PR (1KF/1KQ)")]),
    (VW | SEAT | SKODA, r"^(Polo|Fabia|Ibiza|Cordoba)$", {"9N", "6Y", "6L"}, None, r"^(?!GTI|RS|Cupra|FR)",
     [D(239, 18, 16, rem="Selon code PR"), D(256, 22, 19, rem="Selon code PR (1LQ/1LR/1ZF)"),
      D(288, 25, 22, rem="Selon code PR (1LN/1LP)")],
     [T(200, 201.5, rem="Selon version"), D(230, 9, 7, ventile=False, rem="Selon code PR (1KK)")]),
    (MERCEDES, r"^Classe E$", {"W210"}, None, r"^E (2[0-4]\d|200|220|230|240|250|270|280|290|300|320)",
     [D(288, 25, 22, rem="Selon motorisation"), D(300, 28, 25.4, rem="Selon motorisation")],
     [D(290, 10, 8.3, ventile=False, rem="Selon motorisation")]),
    (MERCEDES, r"^Classe E$", {"W124"}, None, r"^(?!E ?(420|500|36|60))",
     [D(284, 12, 10, ventile=False, rem="Selon motorisation"), D(284, 22, 19.4, rem="Selon motorisation (disque ventilé)")], []),

    # --- Lot B : Passat B5 / A4 B5-B7, Golf III / Vento / Passat B3-B4 ---
    (VW | AUDI, r"^(Passat|A4)$", {"B5", "B6", "B7"}, None, r"^(?!S4|RS4|W8|4\.)",
     [D(280, 22, 20, rem="Selon code PR"), D(282, 25, 23, rem="Selon code PR"), D(288, 25, 23, rem="Selon code PR"),
      D(312, 25, 23, rem="Selon code PR (1LB/1LE/1LT/1LF)"), D(320, 30, 28, rem="Selon code PR (V6 TDI)")],
     [D(245, 10, 8, ventile=False, rem="Selon code PR (1KD/1KF)"), D(255, 10, ventile=False, rem="Selon code PR (1KP)")]),
    (VW, r"^(Golf|Vento|Passat)$", {"Mk3", "1H2", "B3", "B4"}, None, None,
     [D(239, 12, 10, ventile=False, rem="Jantes 14 pouces / selon version"), D(256, 20, 18, rem="Jantes 15 pouces / selon version"),
      D(280, 22, 20, rem="Selon motorisation (VR6, TDI 110)")],
     [T(200, 201, rem="Selon version"), D(226, 10, 8, ventile=False, rem="Selon version (disques AR)")]),

    # === Pas 1000 – lot C : Golf I/II, BMW E30/E36/E46/E39/E87, Mercedes W201/W202/W203 ===
    (VW, r"^(Golf|Jetta)$", {"Mk1","A1"}, None, None,
     [D(239, 10, 8, ventile=False, rem="Selon version"), D(239, 12, 10, ventile=False, rem="Selon version (1.6 75)"),
      D(239, 20, ventile=True, rem="GTI – Fiche revendeur (Mecatechnic)")],
     [T(180, 181)]),
    (VW, r"^(Golf|Jetta)$", {"Mk2","A2"}, None, None,
     [D(239, 10, 8, ventile=False, rem="Selon version"), D(239, 12, 10, ventile=False, rem="Selon version (TD)"),
      D(239, 20, ventile=True, rem="GTI 8v / 1.8 – Fiche revendeur"), D(256, 20, 18, rem="Selon version (GTI 16v, G60)")],
     [T(180, 181, rem="Sans ABS"), T(200, 201, rem="Avec ABS"), D(226, 10, 8, ventile=False, rem="GTI 16v / G60")]),
    (BMW, r"^Série 3$", {"E30"}, None, None,
     [D(260, 12.7, 11.1, ventile=False, rem="Selon version"), D(260, 22, 20.4, rem="Selon version (ABS / 6 cyl.)")],
     [T(228, rem="Selon version (sans ABS)"), D(258, 10, 8.4, ventile=False, rem="Avec ABS")]),
    (BMW, r"^Série 3$", {"E36"}, None, None,
     [D(286, 12, 10.4, ventile=False, rem="Selon version (316i/318i)"), D(286, 22, 20.4)],
     [T(228, rem="Selon version (316i/318i)"), D(280, 10, 8.4, ventile=False)]),
    (BMW, r"^Série 3$", {"E46"}, None, None,
     [D(286, 22, 20.4), D(300, 22, 20.4, rem="Freins renforcés"), D(325, 25, 23.4, rem="330i/330d")],
     [D(276, 19, 17.4), D(294, 19, 17.4, rem="Freins renforcés"), D(320, 22, 20.4, rem="330d")]),
    (BMW, r"^Série 5$", {"E39"}, None, None,
     [D(296, 22, 20.4), D(324, 30, 28.4, rem="Selon motorisation (535i/540i, 530d)")],
     [D(298, 20, 18.4)]),
    (BMW, r"^Série 1$", {"E87","E81","E82","E88"}, None, r"^(?!1M|M )",
     [D(284, 22, rem="Selon version"), D(292, 22, 20.4, rem="Selon version"), D(300, 24, 22.4, rem="Selon version (120d/123d/130i)"),
      D(338, 26, 24.4, rem="Freins Performance")],
     [D(280, 10, 8.4, ventile=False), D(296, 10.5, ventile=False, rem="Selon version"), D(300, 20, 18.4, rem="Selon version")]),
    (MERCEDES, r"^190$", {"W201"}, None, None,
     [D(262, 11, 9, ventile=False, rem="Selon version"), D(262, 22, rem="Selon version (2.3/2.6/Turbo-D) – Fiche revendeur (ATE)"),
      D(284, 22, rem="2.3-16 / 2.5-16 – Fiche revendeur (Meyle)")],
     [D(258, 9, 7.3, ventile=False, rem="Fiche revendeur (Ferodo)")]),
    (MERCEDES, r"^Classe C$", {"W202"}, None, r"^(?!C ?(36|43|55))",
     [D(284, 12, 10, ventile=False, rem="Selon version (C 180)"), D(284, 22, 19.4)],
     []),
    (MERCEDES, r"^(Classe C|CLC)$", {"W203","CL203"}, None, r"^(?!C ?(32|55))",
     [D(288, 25, 22.4), D(300, 28, 25.4, rem="Selon motorisation"), D(330, 28, 26, rem="C 350")],
     [D(278, 9, ventile=False, rem="Selon version"), D(290, 10, 8.3, ventile=False, rem="Selon version")]),

    # === Pas 1000 – lot D : MQB Evo, Renault Mégane II/Scénic II/Laguna II/Clio I-II, Focus II, 406 ===
    (VW | SEAT | SKODA | {"cupra"}, r"^(Golf|Leon|Octavia|Formentor)$", {"Mk8","KL","NX","KM"}, None,
     r"^(?!(GTI|R |VZ|RS|e-Golf|.*Clubsport))",
     [D(276, 24, 21, rem="Selon code PR (1ZF) – cotes MQB reprises de la Golf VII"),
      D(288, 25, 22, rem="Selon code PR (1ZA/1ZD/1LV) – cotes MQB reprises de la Golf VII"),
      D(312, 25, rem="Selon code PR (1ZE/1ZP) – cotes MQB reprises de la Golf VII")],
     [D(272, 10, 8, ventile=False, rem="Selon code PR (1KE) – Fiche revendeur (Blue Print)"),
      D(300, 12, 10, ventile=False, rem="Selon code PR (1KV) – cotes MQB reprises de la Golf VII")]),
    (RENAULT, r"^Mégane$", {"M"}, None, r"^(?!RS)",
     [D(280, 24, 21.8), D(300, 24, 21.8, rem="Selon version")],
     [D(240, 8, 7, ventile=False), D(270, 10, 9, ventile=False, rem="Selon version")]),
    (RENAULT, r"^(Grand )?Scénic$", {"JM"}, None, None,
     [D(280, 24, 21.8), D(300, 24, 21.8, rem="Selon version")],
     [D(270, 10, 9, ventile=False), D(274, 11, 9.5, ventile=False, rem="Selon version (Grand Scénic)")]),
    (RENAULT, r"^Laguna$", {"G"}, None, None,
     [D(280, 24, 21.8, rem="Freins 15\""), D(300, 26, 23.8, rem="Freins 16\"/17\"")],
     [D(274, 11, 9.5, ventile=False)]),
    (FORD, r"^Focus$", {"C307"}, None, r"^(?!ST|RS)",
     [D(278, 25, 23, rem="Freins 15\"/16\""), D(300, 25, rem="Freins 17\"")],
     [T(228, 230.2, rem="Selon version"), D(280, 11, 9, ventile=False, rem="Selon version")]),
    (PEUGEOT, r"^406$", {"D8"}, None, None,
     [D(283, 26, 24, rem="Selon version")],
     [T(228, 230, rem="Selon version"), D(290, 10, 8, ventile=False, rem="Selon version")]),
    (RENAULT, r"^Clio$", {"B/C/S"}, None, r"^(?!V6)",
     [D(238, 12, 10.5, ventile=False, rem="Selon version"), D(238, 20, rem="Selon version"),
      D(259, 20.6, 18.4, rem="Selon version (1.5 dCi 100)"), D(280, 24, 22.4, rem="RS 2.0")],
     [T(180, rem="Selon version"), T(203, rem="Selon version"), D(238, 8, 7, ventile=False, rem="RS / selon version")]),
    (RENAULT, r"^Clio$", {"57"}, None, None,
     [D(238, 12, 10.5, ventile=False, rem="Selon version"), D(238, 20, 17.7, rem="Selon version"),
      D(259, 20.6, 18.4, rem="16S / Williams")],
     [T(180, rem="Selon version"), D(238, 8, 7, ventile=False, rem="Selon version")]),

    # === Pas 1000 – lot E : PSA 306/Xsara/ZX/Xantia, Volvo P2, Alfa 156 ===
    (PEUGEOT | CITROEN, r"^(306|Xsara|ZX)$", {"N3","N6","N2"}, None, None,
     [D(247, 10, 8, ventile=False, rem="Selon version"), D(247, 13, 11, ventile=False, rem="Selon version (Xsara 1.4)"),
      D(247, 20.4, 18.5, rem="Selon version"), D(266, 20.5, 18.6, rem="Selon version"),
      D(283, 22, 20, rem="Selon version (Xsara 2.0 HDi 109 / 2.0 16v)")],
     [T(180, 181, rem="Selon version"), T(228, 230, rem="Selon version"), D(247, 8, 6, ventile=False, rem="Selon version")]),
    (CITROEN, r"^Xantia$", {"X"}, None, None,
     [D(266, 20.5, 18.6, rem="Selon version"), D(283, 22, 20, rem="Selon version"), D(283, 26, 24, rem="Selon version (Turbo / V6)"),
      D(288, 28, 26, rem="Selon version")],
     [D(251, 12, 10.8, ventile=False), D(247, 8, 7, ventile=False, rem="Selon version")]),
    (VOLVO, r"^S60 / V70$", {"P2"}, None, r"^(?!R )",
     [D(286, 26, 23, rem="Freins 15\""), D(305, 28, 25, rem="Freins 16\""), D(320, 28, rem="Freins 17\"")],
     [D(288, 12, 10, ventile=False)]),
    ({"alfa romeo"}, r"^156$", {"932"}, None, r"^(?!GTA)",
     [D(281, 15, 13.2, ventile=False, rem="Selon version (premières séries)"), D(284, 22, 20.2), D(305, 28, 26, rem="Selon motorisation (V6)")],
     [D(251, 10, 9, ventile=False), D(276, 10, 9, ventile=False, rem="Selon version")]),

    # === Pas 1000 – lot F : BMW E34, Peugeot 309, Renault 19, Volvo XC90 I, Mercedes W123 ===
    (BMW, r"^Série 5$", {"E34"}, None, r"^(?!M5)",
     [D(302, 22, 20.4)],
     [D(300, 10, 8.4, ventile=False)]),
    (PEUGEOT, r"^309$", {"10C"}, None, None,
     [D(247, 10, 8, ventile=False, rem="Selon version"), D(247, 20.4, 18.5, rem="Selon version")],
     [T(180, rem="Selon version")]),
    (RENAULT, r"^19$", {"B53"}, None, None,
     [D(238, 12, 10.5, ventile=False, rem="Selon version"), D(238, 20, 17.7, rem="Selon version (16V, TD)")],
     [D(238, 8, 7, ventile=False, rem="Selon version")]),
    (VOLVO, r"^XC90$", {"P2"}, None, None,
     [D(316, 28, 25, rem="Freins 16\""), D(328, 30, 27, rem="Freins 17\""), D(336, 30, 27, rem="Freins 17,5\"")],
     [D(308, 20, rem="Selon version")]),
    (MERCEDES, r"^Classe E$", {"W123"}, None, None,
     [D(278, 12.6, 10.6, ventile=False)],
     []),

    # === Pas 1000 – lot G : Saab 9-3 II, Citroën BX ===
    ({"saab"}, r"^9-3$", {"9-3 II"}, None, r"^(?!Aero 2\.8|.*V6)",
     [D(285, 25, 22, rem="Freins 15\""), D(302, rem="Selon version – Fiche revendeur (Ridex)")],
     [D(278, 11.9, ventile=False, rem="Fiche revendeur")]),
    (CITROEN, r"^BX$", {"XB"}, None, None,
     [D(266, 10, 8, ventile=False, rem="Selon version")],
     [D(224, 7, 5, ventile=False)]),

    # === Pas 1000 – lot H : 308 I/III, C3 I, C4 I, Clio III, Captur II, T-Roc, Série 3 G20, Kona, Renegade ===
    (PEUGEOT, r"^308$", {"T7"}, None, r"^GTi",
     [], [D(290, 12, 10.5, ventile=False, rem="Fiche revendeur (swapland)")]),
    (PEUGEOT, r"^308$", {"T7"}, None, r"(THP|^GT )",
     [D(283, 26, 24, rem="Selon version"), D(302, 26, 24, rem="Selon version")],
     [D(249, 9, 7, ventile=False)]),
    (PEUGEOT, r"^308$", {"T7"}, None, None,
     [D(283, 26, 24)],
     [D(249, 9, 7, ventile=False)]),
    (PEUGEOT, r"^308$", {"P5"}, None, None,
     [D(283, 26, 24, rem="Selon version"), D(304, 28, 26, rem="Selon version")],
     [D(268, 12, 10, ventile=False, rem="Selon version"), D(290, 12, 10, ventile=False, rem="Selon version")]),
    (CITROEN, r"^C3$", {"FC"}, None, r"^(1\.1|1\.4 75|1\.4 HDi 68)",
     [D(266, 13, 11, ventile=False, rem="Selon version"), D(266, 22, 20, rem="Selon version")],
     [T(203)]),
    (CITROEN, r"^C3$", {"FC"}, None, None,
     [D(266, 22, 20)],
     [T(203, rem="Selon version"), D(247, 9, ventile=False, rem="Selon version")]),
    (CITROEN, r"^C4$", {"L"}, None, r"^(VTS|2\.0 HDi|1\.6 THP 150)",
     [D(302, 26, 24)],
     [D(249, 9, 7, ventile=False)]),
    (CITROEN, r"^C4$", {"L"}, None, r"^(2\.0 16v|1\.6 HDi 110|1\.6 THP 140)",
     [D(283, 26, 24)],
     [D(249, 9, 7, ventile=False)]),
    (CITROEN, r"^C4$", {"L"}, None, None,
     [D(266, 22, 20)],
     [D(249, 9, 7, ventile=False)]),
    (RENAULT, r"^Clio$", {"R"}, None, r"^(?!RS)",
     [D(260, 22, 19.8)],
     [D(240, 8, 7, ventile=False, rem="Selon version (tambour sur versions de base)")]),
    (RENAULT, r"^Captur$", {"HJB"}, None, None,
     [D(280, 24, 21.8)],
     []),
    (VW, r"^T-Roc$", {"A1"}, None, r"^(?!R )",
     [D(312, 25, 22, rem="Selon code PR"), D(288, 25, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False)]),
    (BMW, r"^Série 3$", {"G20"}, None, r"^(316d|318d|320i|320d|320e)",
     [D(294, 22, 20.4, rem="Frein standard"), D(348, 36, 34.4, rem="Frein M Sport")],
     [D(345, 24, 22.4, rem="Frein M Sport")]),
    (HYUNDAI, r"^Kona$", {"OS"}, None, r"^Electric",
     [D(305, 25, 23.4)],
     [D(300, 10, 8.4, ventile=False)]),
    (HYUNDAI, r"^Kona$", {"OS"}, None, None,
     [D(305, 25, 23.4, rem="Selon version"), D(280, rem="Selon version")],
     [D(284, 10, 8, ventile=False)]),
    ({"jeep"}, r"^Renegade$", {"BU"}, None, r"(170|180|190|240)$",
     [D(305, 28, 26)],
     [D(278, 12, 10, ventile=False)]),
    ({"jeep"}, r"^Renegade$", {"BU"}, None, None,
     [D(281, 26, 24.2, rem="Selon version"), D(305, 28, 26, rem="Selon version")],
     [D(278, 12, 10, ventile=False)]),
    # === Pas 1000 – lot I : Audi A3 8V/8Y, A4 B8, A6 C7, Classe A W169, Laguna I, 405 ===
    (AUDI, r"^A3$", {"8V"}, None, r"^(?!S3|RS ?3)",
     [D(276, 24, 21, rem="Code PR 1ZF"), D(288, 25, 22, rem="Code PR 1ZE / 1ZP"), D(312, 25, 22, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False, rem="Code PR 1KE"), D(300, 12, 10, ventile=False, rem="Code PR 2ED")]),
    (AUDI, r"^A3$", {"8Y"}, None, r"^(?!S3|RS ?3)",
     [],
     [D(272, ventile=False, rem="Code PR 1KE / 2EC / 2EJ")]),
    (AUDI, r"^A4$", {"B8"}, None, r"^(1\.8|2\.0)",
     [D(320, 30, 28, rem="Selon version"), D(314, 25, 23.5, rem="Selon version")],
     [D(300, 12, 10, ventile=False)]),
    (AUDI, r"^A6$", {"C7"}, None, r"^2\.0 TDI",
     [D(320, 30, 28)],
     []),
    (MERCEDES, r"^Classe A$", {"W169"}, None, r"^A 200 (CDI|Turbo)",
     [D(288, 25, 22.4)],
     [D(258, 8, ventile=False)]),
    (MERCEDES, r"^Classe A$", {"W169"}, None, None,
     [D(276, 22, 19.4)],
     [D(258, 8, ventile=False)]),
    (RENAULT, r"^Laguna$", {"B56"}, {"1"}, r"^2\.0 115",
     [D(262, 22, 19.8)],
     [T(203, 204.5, rem="Selon version"), D(265, 10.5, 9.5, ventile=False, rem="Selon version")]),
    (RENAULT, r"^Laguna$", {"B56"}, None, r"(2\.0 16[vV]|V6|3\.0|2\.2 dT)",
     [D(280, 24, 21.8)],
     [D(265, 10.5, 9.5, ventile=False)]),
    (RENAULT, r"^Laguna$", {"B56"}, {"2"}, r"^(1\.6|1\.8|1\.9)",
     [D(280, 24, 21.8, rem="Selon version")],
     [T(203, 204.5)]),
    (PEUGEOT, r"^405$", {"15B"}, None, r"^(Mi16|2\.0 16v)",
     [D(266, 20.5, 18.6)],
     [D(247, 10, 8, ventile=False)]),
    (PEUGEOT, r"^405$", {"15B"}, {"1"}, r"^1\.9 110",
     [D(266, 10, 8, ventile=False, rem="Selon version"), D(266, 20.5, 18.6, rem="Selon version")],
     [T(228, 230, rem="Selon version"), D(247, 10, 8, ventile=False, rem="Selon version")]),
    # === Pas 1000 – lot J : 307, Astra H, Mégane I, Auris I, C5 I, Kodiaq ===
    (PEUGEOT, r"^307$", {"T5"}, None, r"^(?!2\.0 16v 177)",
     [D(266, 22, 20, rem="Selon version"), D(283, 26, 24, rem="Selon version")],
     [D(247, 9, 7, ventile=False, rem="Selon version"), D(249, 9, 7, ventile=False, rem="Selon version")]),
    (OPEL | {"vauxhall"}, r"^Astra$", {"Astra H", "Astra Mk5 (H)"}, None, r"^(?!2\.0 Turbo|1\.9 CDTI 150)",
     [D(280, 25, 22)],
     []),
    (RENAULT, r"^Mégane$", {"BA"}, {"1"}, r"^(1\.4|1\.6|1\.9 D )",
     [D(238, 12, 10.5, ventile=False, rem="Selon version"), D(238, 20, 17.7, rem="Selon version")],
     [T(203, 204.5)]),
    (RENAULT, r"^Mégane$", {"BA"}, {"1"}, r"^(2\.0 115|1\.9 dTi)",
     [D(259, 20.6, 17.7)],
     [T(203, 204.5)]),
    (RENAULT, r"^Mégane$", {"BA"}, {"2"}, r"^(1\.4 16v|1\.9)",
     [D(259, 20.6, 17.7)],
     [T(203, 204.5)]),
    (RENAULT, r"^Mégane$", {"BA"}, {"2"}, r"^(1\.6 16v|2\.0 16v)",
     [D(280, 24, 21.8)],
     [T(203, 204.5, rem="Selon version"), D(238, 8, 7, ventile=False, rem="Selon version")]),
    (TOYOTA, r"^Auris$", {"E150"}, None, r"^(2\.0 D-4D|2\.2 D-CAT)",
     [D(295, 26, 23.8)],
     [D(270, 10, 8, ventile=False)]),
    (TOYOTA, r"^Auris$", {"E150"}, None, r"^(1\.33|1\.4|1\.6)",
     [D(275, 22, 19)],
     [D(270, 10, 8, ventile=False)]),
    (CITROEN, r"^C5$", {"DC"}, None, r"^2\.2 HDi 133",
     [D(288, 28, 26)],
     [D(276, 14, 12, ventile=False)]),
    (CITROEN, r"^C5$", {"DC"}, None, r"^(1\.8|2\.0|1\.6 HDi)",
     [D(283, 26, 24)],
     [D(276, 14, 12, ventile=False)]),
    (SKODA, r"^Kodiaq$", {"NS"}, None, r"^(?!RS)",
     [D(312, 25, 22, rem="Code PR 1ZA"), D(340, 30, 28, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False, rem="Selon version"), D(300, 12, 10, ventile=False, rem="Selon version")]),
    # === Pas 1000 – lot K : Mini F56, 508 II, Classe B W245, Transporter T5/T6, X1 E84 ===
    (MINI, r"^(Cooper|Mini)$", {"F56"}, None, r"^One",
     [D(280, 22, 20.4)],
     [D(259, 10, 8.4, ventile=False)]),
    (PEUGEOT, r"^508$", {"R8"}, None, r"^(?!PSE)",
     [D(304, 28, 26, rem="Selon version"), D(330, rem="Selon version")],
     [D(290, 12, 10, ventile=False)]),
    (MERCEDES, r"^Classe B$", {"W245"}, None, r"^B 200",
     [D(288, 25, 22.4)],
     [D(258, 8, ventile=False)]),
    (MERCEDES, r"^Classe B$", {"W245"}, None, None,
     [D(276, 22, 19.4)],
     [D(258, 8, ventile=False)]),
    (VW, r"^Transporter$", {"T5", "T6"}, None, r"^(?!ABT)",
     [D(308, 29.5, 25.5, rem="Code PR 2E3 (jantes 16\")"), D(333, 32.5, rem="Selon code PR")],
     [D(294, 22, 19.5)]),
    (BMW, r"^X1$", {"E84"}, None, None,
     [D(312, 24, 22.4, rem="Selon version"), D(348, 30, rem="Selon version")],
     [D(300, 20, 18.4)]),
    # === Pas 1000 – lot L : Trafic III, A4 B9, A5 8T, Série 5 G30, C4 III ===
    (RENAULT, r"^Trafic$", {"X82"}, None, r"^(1\.6|2\.0)",
     [D(296, 28, 23.4)],
     [D(280, 12, 10, ventile=False)]),
    (AUDI, r"^A4$", {"B9"}, None, r"^(2\.0|35|40|30)",
     [D(314, 25, 23, rem="Selon code PR"), D(320, 30, 28, rem="Selon code PR")],
     [D(300, 12, 10, ventile=False, rem="Selon code PR"), D(330, 22, 20, rem="Selon code PR")]),
    (AUDI, r"^A5$", {"8T"}, None, r"^(1\.8|2\.0)",
     [D(314, 25, 23, rem="Code PR 1LT / 1LY"), D(320, 30, 28, rem="Code PR 1LA / 1LB")],
     [D(300, 12, 10, ventile=False, rem="Code PR 1KW / 2EH"), D(330, 22, 20, rem="Code PR 1KP")]),
    (BMW, r"^Série 5$", {"G30"}, None, r"^(530|540|545)",
     [D(330, 24, 22.4, rem="Frein standard"), D(348, rem="Frein M Sport")],
     [D(330, 20, 18.4, rem="Frein standard"), D(345, 24, rem="Frein M Sport")]),
    (CITROEN, r"^C4$", {"C41"}, None, None,
     [D(283, 26, 24, rem="Selon version")],
     [D(268, ventile=False, rem="Selon version")]),
    # === Pas 1000 – lot M : X3 E83/G01, X4 G02, Série 2 F22, Q2, XC90 II, GLK ===
    (BMW, r"^X3$", {"E83"}, None, r"^(?!3\.0sd)",
     [D(325, 25, 23.4)],
     [D(320, 22, 20)]),
    (BMW, r"^(X3|X4)$", {"G01", "G02"}, None, r"^(?!M40)",
     [D(330, 24, rem="Frein standard"), D(348, 30, 28.4, rem="Selon version")],
     [D(345, 24, rem="Frein M Sport")]),
    (BMW, r"^Série 2$", {"F22"}, None, r"^218",
     [D(284, 22, 20.4, rem="Frein standard"), D(340, 30, 28.4, rem="Frein M Sport")],
     [D(290, rem="Frein standard"), D(345, rem="Frein M Sport")]),
    (AUDI, r"^Q2$", {"GA"}, None, r"^(?!SQ2)",
     [D(276, 24, 21, rem="Selon code PR"), D(288, 25, 22, rem="Selon code PR"), D(312, 25, 22, rem="Selon code PR")],
     [D(272, 10, 8, ventile=False)]),
    (VOLVO, r"^XC90$", {"SPA"}, None, None,
     [D(345, 30, 27.5, rem="Freins 18\""), D(366, 30, rem="Freins 19\"")],
     [D(320, 20, 17.5, rem="Selon version"), D(340, rem="Selon version")]),
    (MERCEDES, r"^GLK$", {"X204"}, None, None,
     [D(330, 32, 29.4)],
     [D(300, 22, 19.4)]),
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



# ─────────────────────────── Fixation sur le moyeu ───────────────────────────
# Perçage (nombre de trous × entraxe, ex : 5 × 120) et alésage (centrage) du moyeu, par
# plateforme. Sources : tables de montage roues hubcentric-rings.com, tirewheelguide.com,
# koleso.ee, cararac.com (relevé décembre 2026). Une cote non confirmée reste à None.
# (marques, regex_modele, generations, regex_variante, (trous, entraxe, alesage))
PERCAGES = [
    # Volkswagen / Seat / Skoda / Audi
    (AUDI, r"^Q2$", {"GA"}, None, (5, 112, 57.1)),
    (AUDI, r"^A5$", {"8T"}, None, (5, 112, 66.6)),
    (VW, r"^Transporter$", {"T5", "T6"}, None, (5, 120, 65.1)),
    (SKODA, r"^Kodiaq$", {"NS"}, None, (5, 112, 57.1)),
    (AUDI, r"^A3$", {"8Y"}, None, (5, 112, 57.1)),
    (VW, r"^T-Roc$", {"A1"}, None, (5, 112, 57.1)),
    # Passat B3 G60 Syncro : 4x100 (koleso.ee, fiche par motorisation)
    (VW, r"^Passat$", {"B3"}, r"^G60", (4, 100, 57.1)),
    (VW, r"^(Golf|Vento|Passat)$", {"Mk3", "1H2", "B3", "B4"}, r"^VR6", (5, 100, 57.1)),
    (VW | SEAT, r"^(Golf|Jetta|Vento|Passat|Polo|Ibiza|Cordoba)$", {"Mk1", "A1", "Mk2", "A2", "Mk3", "1H2", "B3", "B4", "6N", "6K"},
     r"^(?!VR6|G60)", (4, 100, 57.1)),
    (VW | SEAT | SKODA | AUDI, r"^(Golf|Bora|New Beetle|Octavia|Leon|Toledo|A3)$", {"Mk4", "1J2", "9C", "1U", "1M", "8L"}, None, (5, 100, 57.1)),
    (VW | SEAT | SKODA | AUDI, r"^(Polo|Ibiza|Cordoba|Fabia|Rapid|Toledo|A1)$", {"9N", "6L", "6Y", "6R", "6C", "AW", "6J", "5J", "NJ", "NH", "8X"},
     None, (5, 100, 57.1)),
    (VW | SEAT | SKODA | AUDI | {"cupra"},
     r"^(Golf|Jetta|Scirocco|Eos|Caddy|Touran|Tiguan|Passat|Octavia|Superb|Yeti|Leon|Altea|Toledo|A3|A4|Formentor)$",
     {"Mk5", "Mk6", "Mk7", "Mk8", "1K2", "16", "13", "1F", "2K", "1T", "5T", "5N", "AD1", "B5", "B6", "B7", "B8",
      "1Z", "5E", "NX", "3T", "3V", "5L", "1P", "5F", "KL", "5P", "8P", "8V", "KM"}, None, (5, 112, 57.1)),
    (AUDI, r"^(A4|A6|Q5)$", {"B8", "B9", "C7", "8R"}, None, (5, 112, 66.6)),
    # BMW
    (BMW, r"^(X3|X4)$", {"G01", "G02"}, None, (5, 112, 66.5)),
    (BMW, r"^(X3|Série 2)$", {"E83", "F22"}, None, (5, 120, 72.6)),
    (BMW, r"^Série 1$", {"F40"}, None, (5, 112, 66.6)),
    (BMW, r"^Série 3$", {"E30"}, None, (4, 100, 57.1)),
    (BMW, r"^(Série [1-5]|X1|X3)$", {"E36", "E46", "E90", "F30", "F32", "E87", "E82", "F20", "E84", "F25", "E34", "E39", "E60", "F10"},
     None, (5, 120, 72.6)),
    (BMW, r"^(Série [35]|X1)$", {"G20", "G30", "F48"}, None, (5, 112, 66.5)),
    (BMW, r"^Série 2$", {"F45"}, None, (5, 112, 66.6)),
    # Mercedes-Benz
    (MERCEDES, r".", None, None, (5, 112, 66.6)),
    # PSA (Peugeot, Citroën, DS) et Opel/Vauxhall sur plateforme PSA
    (CITROEN, r"^C4$", {"C41"}, None, (4, 108, 65.1)),
    (PEUGEOT, r"^508$", {"R8"}, None, (5, 108, 65.1)),
    (PEUGEOT, r"^307$", {"T5"}, None, (4, 108, 65.1)),
    (PEUGEOT, r"^405$", {"15B"}, None, (4, 108, 65.1)),
    (CITROEN, r"^C3$", {"FC"}, None, (4, 108, 65.1)),
    (PEUGEOT, r"^308$", {"P5"}, None, (5, 108, 65.1)),
    (CITROEN, r"^BX$", {"XB"}, None, (4, 108, 65.1)),
    (PEUGEOT | CITROEN | {"ds automobiles", "ds"},
     r"^(206|207|208|2008|306|309|308|3008|C3|C4|DS3|Xsara|ZX)$",
     {"206", "206+", "A7", "A9", "P21", "A94", "P24", "N3", "10C", "T7", "T84", "SC", "SX", "L", "B7", "A55", "N6", "N2"},
     None, (4, 108, 65.1)),
    (PEUGEOT | CITROEN | OPEL, r"^(308|3008|5008|508|C5 Aircross|Grandland)$", {"T9", "P84", "P87", "W2", "C84", "Grandland X"},
     None, (5, 108, 65.1)),
    (PEUGEOT | CITROEN, r"^(406|C5|C4 Picasso)$", {"D8", "DC", "U"}, None, (4, 108, 65.1)),
    (PEUGEOT, r"^407$", {"6D"}, None, (5, 108, 65.1)),
    (CITROEN, r"^C5$", {"RD"}, None, (5, 108, None)),
    (CITROEN, r"^Xantia$", {"X"}, None, (4, 108, 65.1)),
    (CITROEN, r"^C4 Picasso$", {"B78"}, None, (5, 108, 65.1)),
    # Renault / Dacia
    (RENAULT, r"^Trafic$", {"X82"}, None, (5, 114.3, 66.1)),
    (RENAULT, r"^Mégane$", {"BA"}, None, (4, 100, 60.1)),
    (RENAULT, r"^Laguna$", {"B56"}, r"(V6|3\.0)", (5, 108, 60.1)),
    (RENAULT, r"^Laguna$", {"B56"}, r"^2\.0 16v", (5, 108, 60.1)),
    (RENAULT, r"^Laguna$", {"B56"}, r"^(1\.6|1\.8|1\.9|2\.0 1[01]|2\.2 D )", (4, 100, 60.1)),
    (RENAULT, r"^Captur$", {"HJB"}, None, (5, 114.3, 66.1)),
    (RENAULT, r"^Kangoo$", {"KC"}, None, (4, 100, 60.1)),
    (RENAULT, r"^Kangoo$", {"KW"}, None, (5, 108, 60.1)),
    (RENAULT, r"^(19|Clio|Mégane|Scénic)$", {"B53", "57", "B/C/S", "R", "X98", "BF", "M", "JM"}, None, (4, 100, 60.1)),
    (RENAULT, r"^Laguna$", {"G"}, None, (5, 108, 60.1)),
    (RENAULT, r"^(Mégane|Scénic|Laguna|Talisman|Arkana)$", {"Z", "B9A", "JZ", "JFA", "T", "L2M", "LJL"}, None, (5, 114.3, 66.1)),
    (DACIA, r"^Duster$", {"HSA", "HJD"}, None, (5, 114.3, 66.1)),
    (DACIA, r"^(Logan|Sandero)$", None, None, (4, 100, 60.1)),
    # Ford
    (FORD, r"^Fiesta$", {"Mk6", "Mk7"}, None, (4, 108, 63.4)),
    (FORD, r"^(Focus|Kuga|Mondeo)$", {"C307", "C346", "C519", "C394", "C520", "CD345", "CD391"}, None, (5, 108, 63.4)),
    # Opel / Vauxhall
    (OPEL, r"^Astra$", {"Astra H", "Astra Mk5 (H)"}, r"^(1\.6|1\.8|1\.7|1\.9|2\.0)", (5, 110, 65.1)),
    (OPEL, r"^Corsa$", {"Corsa C", "Corsa D", "Corsa E"}, None, (4, 100, 56.6)),
    (OPEL, r"^Astra$", {"Astra J", "Astra Mk6 (J)"}, r"(1\.7 CDTI|2\.0|1\.6 CDTI|1\.6 (SIDI )?Turbo)", (5, 115, 70.2)),
    (OPEL, r"^Astra$", {"Astra J", "Astra Mk6 (J)", "Astra K", "Astra Mk7 (K)"}, None, (5, 105, 56.6)),
    (OPEL, r"^Insignia$", {"Insignia A"}, None, (5, 120, 67.1)),
    # Fiat / Alfa Romeo (alésage Fiat non confirmé)
    (FIAT, r"^Tipo$", {"356"}, None, (5, 98, 58.1)),
    (FIAT | {"abarth"}, r"^(500|500 / 595 / 695|Panda)$", {"312", "319"}, None, (4, 98, None)),
    (FIAT, r"^Bravo$", {"198"}, None, (4, 98, 58.1)),
    (FIAT, r"^(Grande )?Punto$", {"199"}, None, (4, 100, 56.6)),
    ({"alfa romeo"}, r"^156$", {"932"}, None, (5, 98, 58.1)),
    ({"alfa romeo"}, r"^Giulietta$", {"940"}, None, (5, 110, 58.1)),
    ({"alfa romeo"}, r"^MiTo$", {"955"}, None, (4, 98, 58.1)),
    # Mini / Saab
    (MINI, r"^Cooper$", {"R56"}, None, (4, 100, 56.1)),
    (MINI, r"^(Cooper|Countryman)$", {"F56", "F60"}, None, (5, 112, 66.6)),
    (MINI, r"^Countryman$", {"R60"}, None, (5, 120, 72.6)),
    ({"saab"}, r"^9-3$", {"9-3 II"}, None, (5, 110, 65.1)),
    # Asiatiques
    (TOYOTA, r"^Auris$", {"E150"}, None, (5, 114.3, 60.1)),
    (HYUNDAI, r"^Kona$", {"OS"}, None, (5, 114.3, 67.1)),
    ({"jeep"}, r"^Renegade$", {"BU"}, None, (5, 110, 65.1)),
    # Corolla berline européenne 2013-2018 (code E170 ici, « E180 Europe » chez les sites de jantes)
    (TOYOTA, r"^Corolla$", {"E170"}, None, (5, 114.3, 60.1)),
    (TOYOTA, r"^Corolla$", {"E120"}, None, (4, 100, 54.1)),
    (HYUNDAI | KIA, r"^(i30|Tucson|Ceed|XCeed)$", {"FD", "GD", "PD", "TL", "JD", "CD", "CD CUV"}, None, (5, 114.3, 67.1)),
    (NISSAN, r"^(Qashqai|Juke)$", {"J10", "J11", "F15"}, None, (5, 114.3, 66.1)),
    (TOYOTA, r"^Yaris$", {"XP10", "XP90", "XP130"}, None, (4, 100, 54.1)),
    (TOYOTA, r"^Yaris$", {"XP210"}, r"^(?!GR)", (5, 100, 54.1)),
    (TOYOTA, r"^(RAV4|Corolla)$", {"XA40", "XA50", "E150"}, None, (5, 114.3, 60.1)),
    # Volvo
    (VOLVO, r"^XC90$", {"SPA"}, None, (5, 108, 63.4)),
    (VOLVO, r"^(V40|XC40|XC60)$", {"P1-V40", "CMA", "P3", "SPA"}, None, (5, 108, 63.4)),
    (VOLVO, r"^(S60 / V70|XC90)$", {"P2"}, None, (5, 108, None)),
]

_PERCAGES_COMPILES = None


def percage_pour(marque, modele, generation, variante):
    """(trous, entraxe, alésage) de la plateforme, ou None si non renseigné."""
    global _PERCAGES_COMPILES
    if _PERCAGES_COMPILES is None:
        _PERCAGES_COMPILES = [
            ({m.casefold() for m in marques}, re.compile(rm), gens, re.compile(rv) if rv else None, val)
            for marques, rm, gens, rv, val in PERCAGES
        ]
    marque = (marque or "").strip().casefold()
    for marques, rm, gens, rv, val in _PERCAGES_COMPILES:
        if marque not in marques or not rm.search(modele or ""):
            continue
        if gens is not None and (generation or "") not in gens:
            continue
        if rv is not None and not rv.search(variante or ""):
            continue
        return val
    return None


def _avec_percage(specs, val):
    """Copies des spécifications complétées du perçage et de l'alésage (sans écraser une cote saisie)."""
    if not val:
        return specs
    trous, entraxe, alesage = val
    res = []
    for spec in specs:
        spec = dict(spec)
        spec.setdefault("nombre_trous", trous)
        spec.setdefault("entraxe", entraxe)
        spec.setdefault("alesage", alesage)
        res.append(spec)
    return res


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
        val = percage_pour(marque, modele, generation, variante)
        return _avec_percage(av, val), _avec_percage(ar, val)
    return None


def designation(spec, essieu):
    """Libellé court et stable, utilisé comme clé de dédoublonnage."""
    if spec["type_frein"] == "TAMBOUR":
        txt = f"Tambours {essieu}"
        if spec.get("diametre_tambour"):
            txt += f" {spec['diametre_tambour']:g} mm"
        return (txt + _suffixe_percage(spec))[:120]
    txt = f"Disques {essieu} {'ventilés' if spec['type_disques'] == 'VENTILE' else 'pleins'}"
    if spec.get("diametre"):
        txt += f" {spec['diametre']:g}"
        if spec.get("epaisseur"):
            txt += f"×{spec['epaisseur']:g}"
        txt += " mm"
    elif spec.get("epaisseur"):
        txt += f" ép. {spec['epaisseur']:g} mm"
        if spec.get("epaisseur_min"):
            txt += f" (mini {spec['epaisseur_min']:g} mm)"
    if spec.get("epaisseur_min") and not spec.get("epaisseur"):
        txt += f" (mini {spec['epaisseur_min']:g} mm)"
    if spec.get("nombre_pistons"):
        txt += f" – étrier {spec['nombre_pistons']} piston{'s' if spec['nombre_pistons'] > 1 else ''}"
    if spec.get("marque_etrier"):
        txt += f" {spec['marque_etrier']}"
    return (txt + _suffixe_percage(spec))[:120]


def _suffixe_percage(spec):
    """« – 5×120 Ø72.6 » : fait partie de la clé (un même disque peut exister en plusieurs perçages)."""
    if not (spec.get("nombre_trous") and spec.get("entraxe")):
        return ""
    txt = f" – {spec['nombre_trous']}×{spec['entraxe']:g}"
    if spec.get("alesage"):
        txt += f" Ø{spec['alesage']:g}"
    return txt
