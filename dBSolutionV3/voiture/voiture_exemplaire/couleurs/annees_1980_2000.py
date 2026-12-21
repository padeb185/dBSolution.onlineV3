"""Couleurs d'origine des phases 1980-2000 restées sans couleur (sources : nuanciers d'époque, listes de clubs).

Toutes les entrées sont marquées « à vérifier » : nuanciers par division ou par marque, sans affectation fine par modèle.
"""
from . import Cible, Couleur
from .avant_1980_marques import _teinte

_VERIF = "teinte et disponibilité par modèle"
COULEURS = []


def _t(nom):
    n = nom.lower()
    for k, v in [("firemist", None), ("waxberry", "jaune"), ("jadestone", "vert"), ("fern", "gris"), ("sandstone", "beige"),
                 ("sand gray", "gris"), ("gun metal", "gris_anthracite"), ("charcoal", "gris_anthracite"), ("graphite", "bleu_fonce"),
                 ("maple", "rouge_fonce"), ("claret", "rouge_fonce"), ("bordeaux", "rouge_fonce"), ("plum", "violet"), ("orange", "orange"),
                 ("marigold", "jaune"), ("yellow", "jaune"), ("gold", "or"), ("bronze", "bronze"), ("briar", "marron"), ("brown", "marron"),
                 ("saddle", "marron"), ("oak", "marron"), ("doeskin", "beige"), ("flax", "beige"), ("beige", "beige"), ("sand", "beige"),
                 ("aqua", "turquoise"), ("royal blue", "bleu"), ("dark blue", "bleu_fonce"), ("midnight", "gris_anthracite"),
                 ("light blue", "bleu_clair"), ("blue", "bleu"), ("green", "vert"), ("red", "rouge"), ("black", "noir"), ("white", "blanc"),
                 ("silver", "argent"), ("light gray", "gris_clair"), ("gray", "gris"), ("grey", "gris")]:
        if k in n and v:
            return v
    return _teinte(nom)


# --- General Motors (Chevrolet, Buick, Oldsmobile, Pontiac, Cadillac) : nuanciers annuels uniquecarsandparts ---
_GM_PHASES = {
    "Buick": [("Century", "A-body 1982"), ("Electra", "C-body"), ("LeSabre", "H-body 1986"), ("Reatta", "E-body 1988"), ("Regal", "W-body 1988"),
              ("Riviera", "E-body 1986"), ("Skyhawk", "J-body"), ("Skylark", "N-body 1985")],
    "Chevrolet": [("Beretta", "L-body"), ("Camaro", "F-body 1982"), ("Caprice", "Caprice IV"), ("Cavalier", "J-body I"), ("Cavalier", "J-body II"),
                  ("Celebrity", "A-body"), ("Corsica", "L-body")],
    "Oldsmobile": [("442", "G-body"), ("88", "H-body"), ("98", "C-body"), ("Cutlass Calais", "N-body"), ("Cutlass Ciera", "A-body 1982"),
                   ("Cutlass Supreme", "W-body"), ("Firenza", "J-body"), ("Omega", "X-body 1980"), ("Toronado", "E-body 1986"),
                   ("Touring Sedan", "C-body")],
    "Pontiac": [("6000", "A-body 1982"), ("Fiero", "P-body"), ("Firebird", "F-body 1982"), ("Grand Am", "N-body"), ("Parisienne", "B-body 1977"),
                ("Sunbird", "J-body"), ("T1000", "T-body"), ("Trans Am", "F-body 1982")],
    "Cadillac": [("Seville", "K-body 1980"), ("Cimarron", "J-body"), ("DeVille", "C-body"), ("Fleetwood", "C-body"), ("Eldorado", "E-body 1986"),
                 ("Seville", "K-body 1986"), ("Allanté", "Allanté"), ("Brougham", "D-body 1987")],
}
_J = {"Chevrolet": [("Cavalier", "J-body I")], "Pontiac": [("Sunbird", "J-body")]}
_DIV = {"A": ("Chevrolet", "Buick", "Oldsmobile", "Pontiac"), "CP": ("Chevrolet", "Pontiac"), "BO": ("Buick", "Oldsmobile"), "P": ("Pontiac",),
        "B": ("Buick",), "CAD": ("Cadillac",), "J": ("J",)}
_GM_SRC = {1981: "https://uniquecarsandparts.com.au/colour_swatch_chevrolet_1981", 1983: "https://uniquecarsandparts.com.au/colour_swatch_gm_1983",
           1984: "https://uniquecarsandparts.com.au/colour_swatch_gm_1984"}
_GM = {
    1981: """11|White|A;16|Silver Metallic|A;19|Black|A;20|Bright Blue Metallic|A;21|Light Blue Metallic|A;22|Medium Graphite Blue Metallic|A;29|Dark Blue Metallic|A;35|Pastel Waxberry|A;36|Light Waxberry Metallic|A;37|Medium Waxberry Metallic|A;45|Light Jadestone Metallic|A;47|Dark Jadestone Metallic|A;48|Dark Green Metallic|A;51|Bright Yellow|A;54|Gold Metallic|CP;56|Yellow|CP;57|Citrus Orange Metallic|CP;58|Orange Metallic|A;63|Pastel Sandstone|A;67|Dark Brown Metallic|CP;68|Medium Sandstone Metallic|A;69|Dark Sandstone Metallic|A;72|Light Maple Metallic|A;75|Spectra Red|A;77|Dark Maple Metallic|A;84|Charcoal Metallic|CP;11|White|J;16|Silver Metallic|J;19|Black|J;21|Light Blue Metallic|J;22|Bright Blue Metallic|J;29|Dark Blue Metallic|J;45|Light Jadestone Metallic|J;49|Dark Jadestone Metallic|J;55|Gold Wing Metallic|J;57|Marigold|J;63|Pastel Sandstone|J;67|Dark Gold Wing Metallic|J;68|Medium Sandstone Metallic|J;75|Spectra Red|J;78|Dark Claret Metallic|J;84|Charcoal Metallic|J;11|Cotillion White|CAD;16|Sterling Silver Metallic|CAD;19|Sable Black|CAD;21|Steel Blue Metallic|CAD;22|Superior Blue Metallic|CAD;29|Twilight Blue Metallic|CAD;31|Neptune Aqua Metallic|CAD;32|Pepper Green Metallic|CAD;35|Waxberry Yellow|CAD;36|Sierra Gold Metallic|CAD;44|Seaspray Green|CAD;55|Burnished Oak Metallic|CAD;61|Sandstone|CAD;69|Briarwood Brown Metallic|CAD;76|Bordeaux Red Metallic|CAD;89|Norfolk Gray|CAD;90|Azure Blue Firemist Metallic|CAD;91|Desert Sand Firemist Metallic|CAD;92|Victoria Plum Firemist Metallic|CAD;94|Sheffield Gray Firemist Metallic|CAD;96|Jadestone Firemist Metallic|CAD;97|Doeskin Firemist Metallic|CAD;99|Mulberry Gray Firemist Metallic|CAD""",
    1983: """11|White|A;15|Silver Sand Metallic|A;19|Black|A;22|Light Royal Blue Metallic|A;27|Medium Dark Royal Blue Metallic|A;42|Light Gray Fern Metallic|A;48|Dark Gray Fern Metallic|A;55E|Gold Wing Metallic|CP;60|Light Sand Gray|A;62|Light Briar Brown Metallic|A;67|Dark Briar Brown Metallic|A;74|Autumn Maple Metallic|BO;75|Spectra Red|A;78|Dark Autumn Maple Metallic|A;82|Midnight Sand Gray Metallic|CP;87|Medium Gray Fern Metallic|BO;91|Light Flax Metallic|BO""",
    1984: """11|White|A;13|Silver Metallic|BO;14|Silver Metallic|P;15E|Silver Sand Gray Metallic|CP;17|Silver Metallic|A;19|Black|A;21|Light Royal Blue Metallic|BO;22|Light Royal Blue Metallic|A;24|Light Royal Blue Metallic|BO;25|Blue Metallic|P;27|Dark Royal Blue Metallic|A;28|Dark Royal Blue Metallic|BO;39C|Sandstone|BO;42|Light Gray Fern Metallic|A;44|Light Gray Fern Metallic|BO;46|Medium Gray Fern Metallic|BO;48|Dark Gray Fern Metallic|A;55|Gold Wing Metallic|P;59|Frost Beige|A;60|Light Sand Gray|A;62E|Light Briar Brown Metallic|CP;65E|Dark Gold Wing Metallic|CP;67|Dark Briar Brown Metallic|A;68|Dark Sandstone Metallic|BO;69|Very Dark Sandstone Metallic|BO;71|Red|P;72|Crimson Maple Metallic|BO;73|Light Maple Metallic|A;74|Autumn Maple Metallic|BO;75|Spectra Red|A;78|Autumn Maple Metallic|A;82E|Midnight Sand Gray Metallic|CP;84|Gun Metal Metallic|BO;85|Saddle Metallic|BO;87|Medium Sand Gray Metallic|BO""",
}
for an, txt in _GM.items():
    for item in txt.split(";"):
        code, nom, div = item.split("|")
        for marque in _DIV[div]:
            if marque == "J":
                groupes = _J.items()
            else:
                groupes = [(marque, _GM_PHASES[marque])]
            for mq, ph in groupes:
                COULEURS.append(Couleur(mq, code, nom, _t(nom), "metallisee" if "Metallic" in nom else "unie",
                                        [Cible(m, g) for m, g in ph], _GM_SRC[an], annees=(an, an),
                                        remarques=f"Nuancier GM {an} par division (code GM, équivalence DuPont dans la source) ; "
                                                  "pas d'affectation par modèle.", a_verifier=[_VERIF]))

# --- Renault Fuego (marché nord-américain AMC-Renault 1981-1983) : nuanciers uniquecarsandparts ---
_R82 = "https://www.uniquecarsandparts.com.au/colour_swatch_renault_1982"
_R83 = "https://uniquecarsandparts.com.au/colour_swatch_renault_1983"
for code, nom, t, f, src in [("161", "Beige métallisé", "beige", "metallisee", _R82), ("319", "Blanc Monte-Carlo", "blanc", "unie", _R82),
        ("355", "Blanc", "blanc", "unie", _R83), ("402", "Bleu foncé métallisé", "bleu_fonce", "metallisee", _R83),
        ("484", "Bleu foncé métallisé (484)", "bleu_fonce", "metallisee", _R82), ("620", "Gris argent métallisé", "argent", "metallisee", _R82),
        ("679", "Gris", "gris", "unie", _R82), ("694", "Noir", "noir", "unie", _R82), ("705", "Rouge (Rally Red)", "rouge", "unie", _R82),
        ("918", "Vert métallisé", "vert_bouteille", "metallisee", _R82)]:
    COULEURS.append(Couleur("Renault", code, nom, t, f, [Cible("Fuego", "R136")], src, annees=(1981, 1983),
                            remarques="Teinte Fuego du marché américain (AMC-Renault) ; la gamme française a pu être plus large.",
                            a_verifier=[_VERIF]))

# --- Holden Commodore VL (1986-88) : codes GMH « L » (fiche technique VL, uniquecarsandparts) ---
_VL = "https://uniquecarsandparts.com.au/holden_commodore_VL_technical_specifications"
_VL_L = ("10L|Alpine|blanc|U;14L|Azure Silver|argent|M;15L|Asteroid|argent|M;16L|Silverslate|gris|M;21L|Blue Ice|bleu_clair|M;22L|Blue Haze|bleu_clair|M;"
         "23L|Marlin Blue|bleu|M;24L|Morning Blue|bleu|M;25L|Medium Blue|bleu|U;27L|Pacific Blue|bleu|M;28L|Imperial Blue|bleu_fonce|U;"
         "29L|Eucumbene Blue|bleu|M;34L|Blue|bleu|U;45L|Acheron Green|vert|M;46L|Everglade|vert|M;50L|White Gold|or|M;53L|Platinum Gold|or|M;"
         "54L|Medium Yellow|jaune|U;55L|Butternut|jaune|U;60L|Mink|marron|U;62L|Kimberley Bronze|bronze|M;64L|Sandalwood|beige|U;"
         "66L|Mahogany|marron|M;67L|Burnt Orange|orange|U;70L|Jacaranda Mist|violet|M;71L|Opal Fire|rouge|M;72L|Corniche|bronze|M;"
         "73L|Medium Mulberry|rouge|U;74L|Venetian Red|rouge|M;75L|Maranello|rouge|U;76L|Permanent Red|rouge|U;77L|Madeira|rouge_fonce|M;"
         "78L|Port Wine|rouge_fonce|U;80L|Tuxedo Black|noir|U;81L|Timber Green|vert_bouteille|U;82L|Police Blue|bleu_fonce|U;83L|Yellow Blaze|jaune|U")
for item in _VL_L.split(";"):
    code, nom, t, ty = item.split("|")
    COULEURS.append(Couleur("Holden", code, nom, t, "metallisee" if ty == "M" else "unie", [Cible("Commodore", "VL")], _VL,
                            remarques="Code GMH de la gamme VL (certaines teintes réservées aux flottes / police).", a_verifier=[_VERIF]))

# --- Chrysler / Dodge 1982 et 1984 : nuanciers par division (uniquecarsandparts) ---
_CHR_PH = {"Chrysler": [("Fifth Avenue", "M-body"), ("LeBaron", "K-body"), ("Laser", "G-body"), ("New Yorker", "E-body")],
           "Dodge": [("600", "E-body"), ("Aries", "K-body"), ("Caravan", "S"), ("Daytona", "G-body"), ("Mirada", "J-body")]}
_CHR_SRC = {1982: "https://uniquecarsandparts.com.au/colour_swatch_chrysler_1982", 1984: "https://www.uniquecarsandparts.com.au/colour_swatch_chrysler_1984"}
_CHR = {
    1982: "AA9|Dark Charcoal Gray Metallic|CD;AB5|Ensign Blue Metallic|D;AC8|Dark Blue Metallic|D;AM6|Royal Red|C;AT7|Golden Tan|CD;SC9|Nightwatch Blue|CD;TA3|Brite Silver Metallic|CD;TR4|Impact Red|D;TT4|Suede Tan|D;TX9|Black|CD;VA1|Sterling Silver Metallic|CD;VC1|Day Star Blue Metallic|D;VC3|Day Star Blue Metallic|CD;VC4|Glacier Blue Metallic|C;VD4|Heather Mist Metallic|D;VF7|Medium Seaspray Green Metallic|D;VH2|Light Auburn Metallic|C;VH9|Dark Mahogany Metallic|CD;VK8|Dark Spice Metallic|CD;VM8|Morocco Red|CD;VT3|Manila Cream|CD;VT5|Medium Tan|D;VW3|Snow White|CD;VY5|Graphic Yellow|D",
    1984: "AA9|Charcoal Gray Metallic|CD;BB6|Santa Fe Blue Metallic|D;BK6|Spice Metallic|D;BL4|Beige Metallic|CD;BM5|Crimson Red|CD;BT8|Sable Brown|CD;CA1|Radiant Silver Metallic|CD;CA6|Charcoal Pearl Metallic|CD;CC6|Gunmetal Blue Pearl Metallic|CD;CK5|Saddle Brown Metallic|CD;CR6|Garnet Pearl Metallic|CD;CT6|Mink Brown Pearl Metallic|CD;SC9|Nightwatch Blue|CD;TR4|Graphic Red|D;TX9|Black|CD;VC4|Glacier Blue Metallic|D;VW3|Pearl White|CD",
}
for an, txt in _CHR.items():
    for item in txt.split(";"):
        code, nom, div = item.split("|")
        for lettre, marque in (("C", "Chrysler"), ("D", "Dodge")):
            if lettre in div:
                f = "nacree" if "Pearl Metallic" in nom else ("metallisee" if "Metallic" in nom else "unie")
                t = "rouge_fonce" if any(k in nom for k in ("Garnet", "Mahogany", "Morocco")) else ("gris_anthracite" if "Charcoal" in nom else _t(nom))
                COULEURS.append(Couleur(marque, code, nom, t, f, [Cible(m, g) for m, g in _CHR_PH[marque]], _CHR_SRC[an], annees=(an, an),
                                        remarques=f"Nuancier Chrysler Corporation {an} par division ; pas d'affectation par modèle.", a_verifier=[_VERIF]))

# --- Versions sportives : Super 5 GT Turbo (ph. 1 / ph. 2) et 205 GTI 1.9 (ph. 1) — registres classicregister.com ---
_R5GT1 = "https://classicregister.com/field-collection/field-id-3/214"
_R5GT2 = "https://classicregister.com/field-collection/field-id-3/220"
_205GTI = "https://classicregister.com/field-collection/field-id-3/264"
for phase, src, lst in [("1", _R5GT1, [("495", "Bleu Lumière", "bleu", "metallisee"), ("485", "Bleu Alpine", "bleu", "metallisee"),
                                       ("168", "Blanc Nacré", "blanc_nacre", "nacree"), ("348", "Blanc Panda", "blanc", "unie"),
                                       ("620", "Gris Argent", "argent", "metallisee"), ("644", "Gris Cendre", "gris", "metallisee"),
                                       ("694", "Noir", "noir", "unie"), ("705", "Rouge", "rouge", "unie")]),
                        ("2", _R5GT2, [("495", "Bleu Lumière", "bleu", "metallisee"), ("168", "Blanc Nacré", "blanc_nacre", "nacree"),
                                       ("348", "Blanc Panda", "blanc", "unie"), ("389", "Blanc Glacier", "blanc", "unie"),
                                       ("608", "Gris Tungstène", "gris", "metallisee"), ("620", "Gris Argent", "argent", "metallisee"),
                                       ("694", "Noir", "noir", "unie"), ("705", "Rouge", "rouge", "unie"), ("719", "Rouge Flash", "rouge", "unie"),
                                       ("449", "Bleu Sport (Raider)", "bleu", "unie")])]:
    for code, nom, t, f in lst:
        COULEURS.append(Couleur("Renault", code, nom, t, f, [Cible("Super 5", "B40", phase, variantes="GT Turbo")], src,
                                remarques="Teinte relevée pour la Super 5 GT Turbo (registre de passionnés) ; finition déduite du nom.",
                                a_verifier=[_VERIF]))
for code, nom, t, f in [("P0WT", "Blanc Meije", "blanc", "unie"), ("P3XY", "Noir", "noir", "unie"), ("P3KB", "Rouge Vallelunga", "rouge", "unie"),
                        ("M0TW", "Gris Graphite", "gris_anthracite", "metallisee"), ("M0TP", "Gris Futura", "argent", "metallisee")]:
    COULEURS.append(Couleur("Peugeot", code, nom, t, f, [Cible("205", "205", "1", variantes=r"1\.9 GTI")], _205GTI, annees=(1986, 1990),
                            remarques="Teinte 205 GTI 1.9 phase 1 (anciens codes numériques 1574/1600/1607/1584/1585) ; registre de passionnés.",
                            a_verifier=[_VERIF]))

# --- 205 GTI phase 1.5 (1987-1990) : teintes supplémentaires (classicregister.com) ---
_205GTI15 = "https://classicregister.com/field-collection/field-id-3/271"
for code, nom, t, f, rem in [("M1TA", "Gris Magnum", "gris", "metallisee", "teinte de série"),
                             ("M0LZ", "Bleu Topaze", "bleu", "metallisee", "série spéciale / faible diffusion"),
                             ("M0RM", "Vert Sorrento", "vert", "metallisee", "série spéciale / faible diffusion (M4RM sur les dernières)"),
                             ("M0MY", "Bleu Miami", "bleu", "metallisee", "série spéciale / faible diffusion")]:
    COULEURS.append(Couleur("Peugeot", code, nom, t, f, [Cible("205", "205", "1", variantes="GTI")], _205GTI15, annees=(1987, 1990),
                            remarques=f"Teinte 205 GTI phase 1.5 ({rem}) ; registre de passionnés.", a_verifier=[_VERIF]))

# --- Volvo 440/460, 480 et 780 : liste des codes du Volvo Owners Club (UK) ---
_VOC = "https://volvoclub.org.uk/paint_colour_codes.shtml"
_VO_L = """19|Black||7;130|Silver metallic|1985-1986|7;173|Red|1987-1987|7;184|Silver grey metallic|1982-1989|48;189|White|1986-1991|7;199|White|1983-1990|48;200|Blue metallic|1985-1987|7;217|Red|1985-1988|8;218|Arctic blue metallic|1984-1993|48;219|Ocean blue metallic|1985-1991|48;221|Red metallic|1985-1991|48;227|Slate blue|1985-1993|48;228|Dark gray|1986-1994|48;231|Bright red|1987-1993|48;232|Scarab blue metallic|1988-1993|48;233|Tico blue|1988-1992|48;234|Super white|1989-1994|48;235|Bright Red|1991-1995|48;237|Midnight blue|1993-1996|48;238|Wine Red|1993-1999|48;239|White Satin|1994-2001|48;240|Forest Green|1992-1998|48;302|Light green metallic|1986-1990|48;304|Graphite gray metallic|1986-1993|48;305|Black metallic|1987-1994|48;306|Smoke silver metallic|1987-1994|48;308|Beige metallic|1987-1988|48;309|Aubergine metallic|1989-1990|48;311|Lavender metallic|1989-1992|48;312|Pistache metallic|1989-1992|48;313|Champagne gold metallic|1989-1992|48;314|Peacock green metallic|1990-1994|48;315|Hortensia red metallic|1991-1993|48;316|Taupe brown mica metallic|1991-1995|48;317|Pin blue metallic|1991-1995|8;318|Paris blue metallic|1985-|48;319|Steel grey metallic|1993-1996|48;321|Dark green metallic|1993-1995|48;322|Burgundy pearl metallic|1994-1998|48;323|Storm grey metallic|1994-1997|48;324|Silver beige metallic|1994-1998|48;325|Pacific blue metallic|1995-2000|48;326|Olive green metallic|1995-1997|4;327|Violet mica metallic|1996-1998|4;350|Peacock green / Smoke silver metallic||8;400|Beige metallic|1985-1990|7;401|Light brown|1986-1988|7;405|Beige silver metallic|1986-1990|7;407|Blue pearl metallic|1988-1991|7;408|Red pearl metallic|1988-1991|7;418|Regent red pearl metallic|1993-1998|48;419|Pewter silver metallic|1994-1999|48;420|Amethyst pearl metallic|1994-1996|48;604|Midnight blue|1990-2002|48;606|Classic green|1993-1997|48;607|Cream yellow|1993-1994|48"""
_VO_C = {"4": [Cible("440 / 460", "400")], "8": [Cible("480", "480")], "7": [Cible("780", "780")]}
for item in _VO_L.split(";"):
    code, nom, an, m = item.split("|")
    a, _, b = an.partition("-")
    cib = [c for k in m for c in _VO_C[k]]
    t = {"Aubergine": "violet", "Lavender": "violet", "Violet": "violet", "Amethyst": "violet", "Pistache": "vert_clair",
         "Taupe": "marron", "Champagne": "beige", "Hortensia": "rouge", "Burgundy": "rouge_fonce", "Wine": "rouge_fonce", "Regent": "rouge_fonce",
         "Pewter": "argent", "Cream": "creme", "Scarab": "bleu", "Tico": "bleu_clair", "Slate": "bleu", "Olive": "vert_olive"}
    teinte = next((v for k, v in t.items() if k in nom), None) or _t(nom)
    f = "nacree" if "pearl" in nom.lower() or "mica" in nom.lower() else ("metallisee" if "metallic" in nom.lower() else "unie")
    COULEURS.append(Couleur("Volvo", code, nom, teinte, f, cib, _VOC, annees=(int(a) if a else None, int(b) if b else None),
                            remarques="Code Volvo (liste du Volvo Owners Club) ; certaines teintes limitées à certains marchés.",
                            a_verifier=[_VERIF]))

# --- Nuanciers annuels japonais (marché US), colonne « usage » par modèle : uniquecarsandparts ---
def _jap(marque, an, src, lignes, carte):
    for item in lignes.split(";"):
        code, nom, usage = item.split("|")
        cib = []
        for mot, c in carte.items():
            if mot == "*" and usage == "All models" or mot in usage:
                cib += [x for x in c if x not in cib]
        if usage == "All models":
            cib = [x for cs in carte.values() for x in cs]
        if not cib:
            continue
        f = "metallisee" if "Metallic" in nom else "unie"
        t = "rouge_fonce" if "Maroon" in nom or "Claret" in nom or "Regency" in nom else (
            "vert_olive" if nom == "Olive" else ("marron" if "Copper" in nom or "Brown" in nom else _t(nom)))
        COULEURS.append(Couleur(marque, code, nom, t, f, cib, src, annees=(an, an),
                                remarques=f"Nuancier {marque} {an} du marché nord-américain (usage par modèle donné par la source).",
                                a_verifier=[_VERIF]))


_jap("Honda", 1982, "https://uniquecarsandparts.com.au/colour_swatch_honda_1982",
     "BG13M|Yorkshire Green Metallic|Accord;B23M|Windsor Dark Blue Metallic|Accord, Prelude;B25M|Lindsey Blue Metallic|Accord;NH79M|Arctic Silver Metallic|Accord, Prelude, Civic;R42M|Huelva Maroon Metallic|Accord, Prelude;R43M|Paisley Red Metallic|Accord, Prelude;R44M|Aruba Red Metallic|Accord;YR51M|Almeria Beige Metallic|Accord;YR52M|Savoy Brown Metallic|Accord, Prelude, Civic",
     {"Accord": [Cible("Accord", "SY")], "Prelude": [Cible("Prelude", "AB")]})
_jap("Honda", 1984, "https://uniquecarsandparts.com.au/colour_swatch_honda_1984",
     "B23M|Windsor Dark Blue Metallic|Prelude;B26M|Avignon Blue Metallic|Civic;B30M|Stratos Blue Metallic|Accord and Civic;B32M|Baltic Blue Metallic|Civic;NH79M|Arctic Silver Metallic|Prelude and Civic;NH82|Greek White|Accord and Civic;NH84M|Mirage Silver Metallic|Civic and Prelude;NH91M|Graphite Gray Metallic|Accord;NH92M|Gothic Gray Metallic|Civic;R39|Victoria Red|Civic;R46|Dominican Red|Accord and Prelude;R48M|Regency Red Metallic|Accord;R49M|Claret Red Metallic|Civic;YR58|Suede Beige|Civic;YR60M|Champagne Beige Metallic|Civic;YR63M|Copper Brown Metallic|Accord;B25M-3|Lindsey Blue Metallic|Accord;NH81M-3|Slate Gray Metallic|Accord;R43M-3|Paisley Red Metallic|Accord;YR54-3|Desert Tan|Accord",
     {"Accord": [Cible("Accord", "SY")], "Prelude": [Cible("Prelude", "AB")], "Civic": [Cible("Civic", "AG")]})
_jap("Toyota", 1981, "https://uniquecarsandparts.com.au/colour_swatch_toyota_1981A",
     "135|Gray|Supra;137|Silver Metallic|All models;202|Black|All models;309|Freeborn Red|Landcruiser;394|Orange Metallic|Corona, Celica, Tercel;395|Red Metallic|Corona, Supra, Tercel;4A4|Beige Metallic|Corona, Cressida, Supra, Tercel;474|Copper Metallic|Corona, Celica, Cressida, Supra;489|Beige|Celica, Cressida, Pickup;541|Yellow|Corona, Cressida, Landcruiser, Pickup;6A5|Black Metallic|Supra;6A8|Black Metallic|All models;6C5|Green|Landcruiser, Pickup;653|Olive|Landcruiser;681|Green|Landcruiser, Pickup;861|Light Blue Metallic|All models;879|Blue Metallic|Corona, Celica, Cressida, Pickup;888|Light Blue Metallic|Corona, Celica, Supra",
     {"Celica": [Cible("Celica", "A60")], "Supra": [Cible("Supra", "A60")], "Landcruiser": [Cible("Land Cruiser", "J60")]})

# --- Mitsubishi 1987 (usage par modèle, avec « All but ») ---
_MI_C = {"Cordia": Cible("Tredia / Cordia", "A210"), "Tredia": Cible("Tredia / Cordia", "A210"), "Starion": Cible("Starion", "A180"),
         "Mirage": Cible("Colt", "C1A")}
for item in ("B76|Baltic Blue Metallic|-Cordia,Starion;H39|Kaiser Silver Metallic|Cordia;H43|Bright Silver Metallic|-Mirage;L83|Palermo Gray Metallic|Mirage,Starion;"
             "R04|Rio Red|Cordia,Starion;R52|California Red|Mirage;R64|Red Metallic|Cordia,Tredia;S25|Mohave Beige|Mirage,Tredia;S83|Dakota Sand Metallic|Mirage;"
             "W18|Rocky White|-;X15|Serbia Black|-").split(";"):
    code, nom, us = item.split("|")
    if us.startswith("-"):
        exclus = set(us[1:].split(",")) - {""}
        mods = [m for m in _MI_C if m not in exclus]
    else:
        mods = us.split(",")
    cib = []
    for m in mods:
        if _MI_C[m] not in cib:
            cib.append(_MI_C[m])
    if cib:
        COULEURS.append(Couleur("Mitsubishi", code, nom, _t(nom), "metallisee" if "Metallic" in nom else "unie", cib,
                                "https://www.uniquecarsandparts.com.au/colour_swatch_mitsubishi_1987", annees=(1987, 1987),
                                remarques="Nuancier Mitsubishi 1987 du marché nord-américain (Mirage = Colt) ; usage par modèle donné par la source.",
                                a_verifier=[_VERIF]))

# --- Subaru 1986 / 1987 (marché nord-américain ; « Sedan » = Leone, « XT Coupe » = XT) ---
_SU = {"All": [Cible("Leone", "AA"), Cible("XT", "XT / Alcyone"), Cible("Justy", "KA")], "Sedan": [Cible("Leone", "AA")], "XT": [Cible("XT", "XT / Alcyone")]}
for an, txt in [(1986, "74|Extra Black|XT;92|Gull Gray|All;392|Lightning Silver Metallic|All;535|Herb Green Metallic|Sedan;544|Liberty White|All;547|Flare Red|All;567|Marina Blue Metallic|All;569|Crest Brown Metallic|Sedan;570|Grace Beige|Sedan;572|Space Blue|XT;646|Twilight Blue Metallic|Sedan;654|Lucent Gray Metallic|All;685|Mica Red Metallic|All"),
                (1987, "74|Extra Black|All;92|Gull Gray|All;544|Liberty White|All;547|Flare Red|All;592|Lightning Silver Metallic|All;646|Twilight Blue Metallic|Sedan;654|Lucent Gray Metallic|All;685|Mica Red Metallic|All;726|Splendor Red|All;736|Lake Blue Metallic|All;748|Maple Beige|All;749|Cinnamon Metallic|All;764|Champagne Gold Metallic|All;787|Moon Silver Metallic|All")]:
    for item in txt.split(";"):
        code, nom, us = item.split("|")
        t = "marron" if "Cinnamon" in nom else _t(nom)
        COULEURS.append(Couleur("Subaru", code, nom, t, "metallisee" if "Metallic" in nom else "unie", _SU[us],
                                f"https://uniquecarsandparts.com.au/colour_swatch_subaru_{an}", annees=(an, an),
                                remarques=f"Nuancier Subaru {an} du marché nord-américain ; « All Models » appliqué aux Leone, XT et Justy.",
                                a_verifier=[_VERIF]))


# =====================================================================================================
# Listes de vendeurs de peinture de retouche (AutomotiveTouchup, par modèle et millésime US).
# Acceptées à la demande de l'utilisateur (21/12/2026) malgré des contaminations constatées :
# une liste peut contenir des teintes d'autres millésimes ou d'autres marchés. Toutes « à vérifier ».
# =====================================================================================================
_AT_VERIF = "liste de vendeur de retouche (peut inclure des teintes d'autres années / marchés)"


def _at(marque, cibles, an, url, liste):
    vus = set()
    for item in liste.split(";"):
        nom, codes = item.split("|")
        code = codes.split(",")[0].strip()
        if code in vus:
            continue
        vus.add(code)
        n = nom.split(",")[0].strip()
        f = "nacree" if ("Pearl" in n or "Mica" in n) else ("metallisee" if "Metallic" in n else "unie")
        t = ("rouge_fonce" if any(k in n for k in ("Wine", "Maroon", "Burgundy", "Dark Red", "Claret", "Rose"))
             else "violet" if "Amethyst" in n else _t(n))
        COULEURS.append(Couleur(marque, code, n, t, f, cibles, url, annees=(an, an),
                                remarques=f"Teinte relevée sur la liste {marque} {an} d'un vendeur de peinture de retouche (marché US).",
                                a_verifier=[_VERIF, _AT_VERIF]))


_AT = "https://www.automotivetouchup.com/touch-up-paint/{}/{}/{}"
_at("Toyota", [Cible("Camry", "V10")], 1985, _AT.format("toyota", 1985, "camry"),
    "Super White II|040;Silver Metallic|148;Black|202;Dark Red|3F1;New White|041;Light Beige Metallic|4D2;Camel Beige Metallic|4D3;Grayish Brown Metallic|4E5;Beige Metallic|4E6;Light Blue Metallic|894;Light Blue Metallic|8C7")
_at("Toyota", [Cible("Camry", "V20")], 1989, _AT.format("toyota", 1989, "camry"),
    "Super White II|040;New White|041;Diamond White Pearl|051;Silver Metallic|148;Medium Gray Metallic|157;Silver Metallic|164;Dark Gray Metallic|167;Astral Silver Metallic|173;Platinum Silver Metallic|176;Bluish Gray Metallic|182;Blue Slate Metallic|183;Black|202;Satin Black Metallic|205;Dark Red|3F1;Medium Red Pearl|3H4;Camel Beige Metallic|4D3;Light Copper Metallic|4J6;Light Beige Metallic|4K1;Green Metallic|6H8;Light Blue Metallic|8D8;Dark Blue Metallic|8E3;Blue Mist Metallic|8G2;Dark Blue Pearl|8G5")
_at("Toyota", [Cible("Celica", "T160")], 1987, _AT.format("toyota", 1987, "celica"),
    "Super White II|040;New White|041;Silver Metallic|148;Gray Metallic|159;Bluish Gray Metallic|163;Silver Metallic|164;Dark Gray Metallic|167;Grey Metallic|168;Black|202;Black Metallic|204;Champagne Metallic|3E3;Super Red II|3E5;Red Metallic|3G7;Wine Red Metallic|3G9;Light Beige Metallic|4D2;Beige Metallic|4E6;Dark Blue Metallic|8B4;Light Blue Metallic|8C7;Blue Metallic|8D7;Light Blue Metallic|8D8;Dark Blue Metallic|8E3;Amethyst Silver Metallic|920")
_at("Toyota", [Cible("Corolla", "E90")], 1990, _AT.format("toyota", 1990, "corolla"),
    "Super White II|040;New White|041;Medium Gray Metallic|157;Silver Metallic|164;Gray Metallic|168;Astral Silver Metallic|173;Bluish Gray Metallic|182;Black|202;Black Metallic|204;Super Red II|3E5;Bright Red|3E6;Dark Red|3F1;Medium Red Pearl|3H4;Beige Metallic|4G8;Ivory|4H8;Light Beige Metallic|4K1;Emerald Green Metallic|6J4;Light Blue Metallic|8D8;Dark Blue Metallic|8E3;Blue Mist Metallic|8G2")
_at("Honda", [Cible("Accord", "CA")], 1987, _AT.format("honda", 1987, "accord"),
    "Stratos Blue Metallic|B30M;Astral Blue Metallic|B31M;Sonic Blue Metallic|B33MZ;Montreal Blue Metallic|B35M;Florence Blue Metallic|B37M;Granada Black Pearl|NH503P;Polar White|NH512;Graphite Gray Metallic|NH91M;Blade Silver Metallic|NH95M;Phoenix Red|R51;Misty Beige Metallic|YR59M;Champagne Beige Metallic|YR60M")
_at("Honda", [Cible("Civic", "ED")], 1989, _AT.format("honda", 1989, "civic"),
    "Florence Blue Metallic|B37M;Superior Blue Metallic|B47M;Laurel Blue Metallic|B49M;Wien Blue Pearl|B52P;La Mer Green Metallic|G60M;Asturias Gray Metallic|NH502M;Granada Black Pearl|NH503P;Polar White|NH512;Flint Black Metallic|NH526M;Charcoal Granite Metallic|NH531M;Blade Silver Metallic|NH95M;Phoenix Red|R51;Rio Red|R63;Cardinal Red Metallic|R66M;Laguna Gold Metallic|YR87M;Almond Cream|YR88;Tuscany Taupe Metallic|YR92M-3")
_at("Honda", [Cible("CRX", "AS")], 1985, _AT.format("honda", 1985, "crx"),
    "Astral Blue Metallic|B31M;Baltic Blue|B32;Harvest Green Metallic|BG15M;Blackburn Black Metallic|NH80M;Greek White|NH82;Gothic Gray Metallic|NH92M;Victoria Red|R39;Aruba Red Metallic|R44M")
_at("Honda", [Cible("CRX", "EF")], 1989, _AT.format("honda", 1989, "crx"),
    "Superior Blue Metallic|B47M;Polar White|NH512;Flint Black Metallic|NH526M;Blade Silver Metallic|NH95M;Rio Red|R63;Barbados Yellow|Y49;Almond Cream|YR88")
_at("Honda", [Cible("Prelude", "BA")], 1989, _AT.format("honda", 1989, "prelude"),
    "Florence Blue Metallic|B37M;Laurel Blue Metallic|B49M;Granada Black Pearl|NH503P;Polar White|NH512;Noble Silver Metallic|NH516M;Graphite Gray Metallic|NH91M;Phoenix Red|R51;Barbados Yellow|Y49;Laguna Gold Metallic|YR87M")
_at("Nissan", [Cible("Stanza", "T11")], 1984, _AT.format("nissan", 1984, "stanza"),
    "Mint White|002;Silver Metallic|006;Regatta Red|013;Blue Mist Metallic|106;Cadet Blue Metallic|109;Light Pewter Metallic|210;Light Blue Metallic|229;Dark Blue Metallic|232;Super White|326;Alpine White|805")
_at("Nissan", [Cible("Sunny", "B11")], 1984, _AT.format("nissan", 1984, "sentra"),
    "Mint White|002;Regatta Red|013;Blue Mist Metallic|106;Cadet Blue Metallic|109;Orange|419")
_at("Nissan", [Cible("Sunny", "B12")], 1988, _AT.format("nissan", 1988, "sentra"),
    "Mint White|002;Regatta Red|013;Blue Mist Metallic|106;Orange|419;Dark Blue|424;Bright Blue Metallic|426;Light Beige Metallic|449;Dark Gray Metallic|463;Bright Red|465;Thunder Black|505;Hot Red|526;Vail White|531;Silver Frost Metallic|549;Champagne Pearl|656;Aztec Red|AG2;Cherry Red Pearl|AH3;Crystal Blue Metallic|B16;Winter Blue Metallic|BG6")
_at("Toyota", [Cible("Corolla", "E80")], 1985, _AT.format("toyota", 1985, "corolla"),
    "Super White II|040;Dark Gray Metallic|136;Haze Gray Metallic|141;Silver Metallic|147;Bluish Silver Metallic|160;Black|202;Rose Grey Metallic|3C7;Garnet Red Metallic|3E4;Super Red|3E5;Red|3E6;Dark Red|3F1;New White|041;Deep Brown Metallic|490;Light Beige Metallic|4D2;Light Topaz Metallic|4E1;Ivory|4E7;Brown Metallic|4G5;Medium Blue|857;Dark Blue Metallic|884;Light Blue Metallic|8A8;Blue Metallic|8A9;Blue Metallic|8B5;Light Blue Metallic|8C7")
_at("Toyota", [Cible("Land Cruiser", "J80")], 1994, _AT.format("toyota", 1994, "land-cruiser"),
    "White|033;Super White II|040;Dark Gray Metallic|138;Bluish Silver Metallic|181;Blue Slate Metallic|183;Black|202;Black Metallic|204;Medium Red Pearl|3H4;Cardinal Red|3H7;Sunfire Red Pearl|3K4;Magenta Mica|3L3;Camel Beige Metallic|4D3;Beige|4E9;Light Beige Metallic|4K1;Flaxen Mica|4M7;Cashmere Beige Metallic|4M9;Dark Emerald Pearl|6M1;Dark Grayish Olive Metallic|6M7;Medium Blue|857;Blue|8B2;Dark Blue Pearl|8K0;Bright Blue Metallic|8K4")
_at("Mazda", [Cible("MX-6", "GD / GE")], 1990, _AT.format("mazda", 1990, "mx6"),
    "Winning Silver Metallic|1F;Shadow Gray Mica|1H;Silver Stone Metallic|3L;Harbor Blue Metallic|5D;Brave Blue Mica|5N;Porcelain Silver Metallic|5P;Graceful Red Mica|6L;Black Onyx|NN;Brilliant Black|PZ;Sunrise Red|RH;Blaze Red|SQ;Crystal White|UC")
_at("Toyota", [Cible("Hilux", "N50 / N60")], 1986, _AT.format("toyota", 1986, "truck"),
    "Silver Metallic|147;Black|202;Black Metallic|204;White|033;Wine Red|3B2;Red|3D7;Bright Gold Metallic|3D8;Garnet Red Metallic|3E4;Brown Metallic|4A7;Light Yellow|557;Medium Blue|8A1;Blue|8B2;Light Blue Metallic|8C7;Light Blue Metallic|8D8")
_at("Toyota", [Cible("Hilux", "N80")], 1992, _AT.format("toyota", 1992, "truck"),
    "White|033;Dark Gray Metallic|138;Silver Metallic|147;Blue Gray Metallic|179;Black|202;Black Metallic|204;Red|391;Medium Red Pearl|3H4;Cardinal Red|3H7;Garnet Pearl|3K3;Sunfire Red Pearl|3K4;White|045;Desert Tan|4J9;Yellow|541;Light Olive|6A9;Forest Green Metallic|6J7;Medium Blue|8A1;Blue|8B2;Dark Blue|8E2;Dark Blue Pearl|8E3;Bright Blue Metallic|8H8")
_at("Toyota", [Cible("Paseo", "L40 / L50")], 1995, _AT.format("toyota", 1995, "paseo"),
    "Super White II|040;Astral Silver Metallic|173;Platinum Silver Metallic|176;Bluish Silver Metallic|1A0;Satin Black Metallic|205;Super Red|3E5;Medium Red Pearl|3H4;Garnet Red Pearl|3J7;Sunfire Red Pearl|3K4;Magenta Mica|3L3;Sierra Green Metallic|6N7;Turquoise Mica|746;Bright Iris Pearl|8K9")
_at("Subaru", [Cible("Legacy", "BD")], 1996, _AT.format("subaru", 1996, "legacy"),
    "Glacier White|230;Liquid Silver Metallic|249;Quick Silver Metallic|262;Claret Metallic|265;Crimson Pearl|309;Aegean Blue Metallic|340;Spruce Pearl|433;Wintergreen Metallic|444;Taupe Metallic|45B;Deep Sapphire Pearl|466;Blue Iris Metallic|49A;Slate Metallic|49B;Aspen White|51E;Brisbane Blue Pearl|52D;Dark Red Mica II|53D;Rio Red|946;Mica Ruby Pearl|947")
_at("Subaru", [Cible("Outback", "BG")], 1997, _AT.format("subaru", 1997, "legacy"),
    "Glacier White|230;Quick Silver Metallic|262;Claret Metallic|265;Aegean Blue Metallic|340;Spruce Pearl|433;Wintergreen Metallic|444;Deep Sapphire Pearl|466;Slate Metallic|49B;Aspen White|51E;Brisbane Blue Pearl|52D;Dark Red Mica II|53D;Black Granite Pearl|54A;Sydney Blue Pearl|55A;Warm Gray|88N;Rio Red|946;Mica Ruby Pearl|947")
_at("Mitsubishi", [Cible("Space Wagon", "N30")], 1993, _AT.format("mitsubishi", 1993, "expo"),
    "Barbados Blue Metallic|B42;Somerset Blue Metallic|B45;Acapulco Green|B60;Light Sierra Silver Metallic|S03;Bothnia Blue Metallic|T25;Sophia White|W09;Cardiff Blue Mica|B01;Lucerne Green Mica|G35;Norfolk Green|G49;Ascot Silver Metallic|H84;Mojave Brown Metallic|C41;Baja Red|R82;Morocco Red Mica|R25;Concord Berry Mica|R99;Nairobi Beige Metallic|S22;Balboa Blue Mica|T88;Albany Black Mica|X02;Lamp Black|X63")
_at("Mazda", [Cible("Mazda 323", "BD")], 1983, _AT.format("mazda", 1983, "glc"),
    "Lime Green Metallic|G6;Sparkling Black Metallic|H1;Sunbeam Silver Metallic|K3;Tornado Silver Metallic|K8;Shine Gold Metallic|M6;Renaissance Metallic|R3;Sunrise Red|RH;Sicily Brown Metallic|T2;Stardust Blue Metallic|U2;Misty Blue Metallic|U6;Seaside Blue Metallic|U9;Tender Blue Metallic|V3;Canal Blue Metallic|V4;Gleam Ivory|VE;Calm Beige|VF;Formula White|WT;Bronze Brown Metallic|Y8;Space Yellow|YW")
_at("Hyundai", [Cible("Accent", "X3")], 1997, _AT.format("hyundai", 1997, "accent"),
    "Bright Silver Metallic|BX;Ebony Black|EB;Napoli Blue Mica|EA;Emerald Green Mica|EG;Cherry Red|FW;Warm Grey Metallic|GP;Vivid Yellow|IA;Light Gray|LT;Morocco Red Mica|MT;Glacier Silver Metallic|MW;Noble White|NW;Indigo Pearl|PQ;Mint Green Metallic|QW;Pale Violet Metallic|RQ;Stone Gray Metallic|SH;Madras Green Metallic|XT;Marlborough Red|XW;Potomac Blue|YA;Creamy White|YC;Cape Blue Metallic|YV;Aquamarine Metallic|ZO;Steel Gray Metallic|ZS")
_at("Hyundai", [Cible("Sonata", "Y3")], 1995, _AT.format("hyundai", 1995, "sonata"),
    "Polar Gray Metallic|BC;Ebony Black|EB;Napoli Blue Mica|EA;Peacock Green Metallic|FM;Vivid Yellow|IA;Deep Brick Red Pearl|IM;Dark Rosewood Metallic|IT;Deep Blue Pearl|JT;Forest Green Mica|KJ;Glacier Silver Metallic|MW;Noble White|NW;Sandalwood Metallic|OU;Lavender Blue Metallic|OX;Indigo Pearl|PQ;Wine Red Mica|RS;Garnet Red Pearl|TC;Desert Sand Metallic|VW;Ruby Red Mica|XB;Azure Blue|XJ;Celestial Blue Mica|XY;Cape Blue Metallic|YV;Prussian Blue Metallic|ZK;Aquamarine Metallic|ZO;Steel Gray Metallic|ZS")
_at("Hyundai", [Cible("Lantra", "J1")], 1993, _AT.format("hyundai", 1993, "elantra"),
    "Polar Gray Metallic|BC;Rich Black|EB;Napoli Blue Mica|EA;Champagne Beige Metallic|ET;Chameleon Metallic|FC;Peacock Green Metallic|FM;Dark Green Mica|KM;Light Gray|LT;Glacier Silver Metallic|MW;Noble White|NW;Catalina Blue Metallic|PV;Wine Red Mica|RS;Garnet Red Pearl|TC;Mars Red|TD;Rose Bud Mica|XB")
_at("Suzuki", [Cible("Vitara", "ET/TA")], 1992, _AT.format("suzuki", 1992, "sidekick"),
    "Fantasy Black|07B;Superior White|26U;Flash Red|15P;Deep Blue Pearl|1FG;Ocean Ice Metallic|1FH;Flash Yellow|1HG;Aqua Metallic|1HT;Breakwater Pearl|1RZ;Apple Red|37V;Charcoal Gray Metallic|38B;Frosty Blue Metallic|38C;Dark Blue Metallic|OAA;Platinum Metallic|ODE;Midnight Black Metallic|ODG;Pearl Red|OFT;Medium Red Metallic|OUE;Dark Classic Jade Metallic|OVP;Warm Silver Metallic|Y26;Scuba Blue Metallic|Y29")
_at("Suzuki", [Cible("Jimny", "SJ")], 1988, _AT.format("suzuki", 1988, "samurai"),
    "Superior White|26U;Green|19H;Teal Green Metallic|27G;Frosty Blue Metallic|38C;Platinum Metallic|ODE")
_at("Daihatsu", [Cible("Charade", "G100")], 1990, _AT.format("daihatsu", 1990, "charade"),
    "Black|202;Black Metallic|6A5;Dark Blue Metallic|8B4;Light Blue Metallic|B16;Dark Blue|B17;Green|G07;Green Metallic|G08;Silver Metallic|S07;Daihatsu Red|R06;Gun Metallic|S04;Beige Metallic|T03;Gold Metallic|T09;Charade White|W05;Pearl White|W09;Yellow|Y04")
_at("Nissan", [Cible("Primera", "P10")], 1992, _AT.format("infiniti", 1992, "g20"),
    "White Birch|326;Red Berry|AG2;Burgundy Berry|AH2;Beige Pebble Metallic|CG2;White Sandstone|CH0;Dark Beige Pebble Metallic|CJ0;Black Emerald Metallic|DJ2;Gray Charcoal Metallic|KH2;Super Black|KH3;Beige Pearl|KJ1;Silver Crystal Metallic|KL0;Blue Slate Metallic|LH1;Blue Lapis Pearl|TH1")
_at("Daihatsu", [Cible("Rocky", "F70")], 1990, _AT.format("daihatsu", 1990, "rocky"),
    "White|045;Gray Metallic|168;Black|202;Red|3E7;Red Mica|3H1;Black Metallic|6A5;Dark Blue Metallic|8G4;Green|G05")
_at("Isuzu", [Cible("Amigo", "UBS", "1")], 1991, _AT.format("isuzu", 1991, "amigo"),
    "Orchid Pink Metallic|704;Electric Blue Metallic|709;Pure White|811;Spark Blue|813;Cobalt Blue Mica|816;Pewter Metallic|825;Black|826;Flare Red|831;Iron Gray Metallic|849;Seychelles Blue|883")
_at("Suzuki", [Cible("X-90", "LB11S")], 1997, _AT.format("suzuki", 1997, "x-90"),
    "Mercury Silver Metallic|1VN;Miami Blue Metallic|OBM;Platinum Metallic|ODE;Midnight Black Metallic|ODG;Antares Red|Y28;Reddish Blue Metallic|Y31;Aqua Green Metallic|Z01;British Green Metallic|Z1D;Cedar Green Metallic|ZOM")
_at("Daewoo", [Cible("Nubira", "J100")], 1999, _AT.format("daewoo", 1999, "nubira"),
    "Casablanca White|10L;Galaxy White|11U;Poly Silver Metallic|92U;Moonstone Beige Metallic|61U;Pacific Blue Mica Metallic|20U;Aqua Blue Metallic|22U;Regatta Blue Pearl|24U;Royal Blue Metallic|28U;Sherwood Green Metallic|40U;Deep Bluish Green Mica|42U;Brighton Gold Metallic|60U;Khaki Beige Metallic|62U;Autumn Brown Metallic|69U;Red Rock Mica|70U;Super Red|73L;Espanol Red Mica|74U;Streamline Grey Mica|81U;Greenish Grey Metallic|82U")
_at("Buick", [Cible("Regal", "W-body 1988")], 1990, _AT.format("buick", 1990, "regal"),
    "Silver Metallic|13;Black|19;Medium Maui Blue Metallic|23;Medium Sapphire Blue Metallic|27;Black Sapphire Metallic|28;Camel Beige|57;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76;Bright Red|81")
for _m in ("Dodge", "Plymouth"):
    _at(_m, [Cible("Spirit" if _m == "Dodge" else "Acclaim", "AA-body" if _m == "Dodge" else "AA")], 1991, _AT.format("dodge", 1991, "spirit"),
        "Black|DX8;Black Cherry Pearl|FM9;Claret Red Metallic|GM4;White Knuckle|GW7;Platinum Silver Metallic|HD1;Dark Quartz Gray Metallic|HD8;Light Blue Satin Glow Metallic|KBD;Radiant Fire|KRB;Light Champagne Metallic|KV4;Medium Water Blue Satin Glow Metallic|PBF;Dusty Rose Metallic|PM7")
for _m in ("Dodge", "Plymouth", "Chrysler"):
    _at(_m, [Cible("Neon", "PL", "1")], 1997, _AT.format("dodge", 1997, "neon"),
        "Black|DX8;White Knuckle|GW7;Bright Platinum Metallic|MS4;Lapis Blue|PC4;Light Iris Metallic|PC5;Brilliant Blue Metallic|PCH;Deep Amethyst Pearl|PCN;Deep Hunter Green Pearl|PG8;Emerald Green Metallic|PGS;Magenta|PH1;Medium Fern Metallic|PJP;Bright Jade Satin Metallic|PQM;Flame Red|PR4;Strawberry Metallic|PRE;Stone White|PW1;Light Gold Metallic|PYL")
_at("Lincoln", [Cible("Mark VII", "Mark VII")], 1988, _AT.format("lincoln", 1988, "mark-vii"),
    "Light Titanium Metallic|11;Black|12;Crystal Metallic|19;Graphite Metallic|1J;Smoke|1K;Dark Titanium Metallic|1T;Medium Cabernet|2H;Maroon|2L;Cinnabar Metallic|5C;Medium Sandalwood Metallic|62;Light Sandalwood Metallic|63;Light Sandalwood|6K;Shadow Blue Metallic|78;Medium Shadow Blue Metallic|7P;Rose Quartz Metallic|8N;Light Desert Tan|8Q;Dark Cabernet Metallic|9P")
_at("Lincoln", [Cible("Mark VIII", "Mark VIII")], 1995, _AT.format("lincoln", 1995, "mark-viii"),
    "Electric Current Red Metallic|EG;Mocha Frost Metallic|DD;Pumice Metallic|DK;Bronze Frost Metallic|DP;Evergreen Frost Metallic|FE;Berry Metallic|FJ;Cordovan Metallic|FZ;Light Medium Aubergine Metallic|GD;Currant Red Metallic|GF;Red Nightmist Metallic|GK;Ivory Metallic|HA;Clear Blue Frost Metallic|MD;Deep Jewel Green Metallic|PA;Venetian Blue Metallic|TA;Medium Graphite Metallic|TR;Silver Frost Metallic|TS;Ebony|UA;Opal Pearlescent Metallic|WK;Performance White|WT;Portofino Blue Metallic|XB;Portofino Metallic|XC")
_at("Lincoln", [Cible("Town Car", "Panther", "2")], 1994, _AT.format("lincoln", 1994, "town-car"),
    "Aquamarine Frost Metallic|DG;Pumice Metallic|DK;Evergreen Frost Metallic|FE;Currant Red Metallic|GF;Red Nightmist Metallic|GK;Clear Blue Frost Metallic|MD;Deep Jewel Green Metallic|PA;Ebony|UA;Opal Frost Metallic|WJ;Opal Pearlescent Metallic|WK;Midnight Opal Metallic|WL;Performance White|WT;Portofino Blue Metallic|XB;Portofino Metallic|XC")
_at("Chrysler", [Cible("New Yorker", "LH")], 1995, _AT.format("chrysler", 1995, "new-yorker"),
    "Dark Quartz Gray Metallic|HD8;Black|DX8;Bright White|GW7;Radiant Fire Metallic|LRF;Driftwood Satin Metallic|MFA;Wildberry Metallic|MMB;Bright Platinum Metallic|MS4;Spruce Metallic|PPE;Emerald Green Metallic|PGF;Candyapple Red Metallic|PH2;Char-Gold Satin Metallic|PJ8;Orchid Metallic|PMH;Medium Blue Metallic|RB3")
_at("Cadillac", [Cible("DeVille", "K-body")], 1995, _AT.format("cadillac", 1995, "deville"),
    "Dark Green Gray Metallic|18;Light Driftwood Metallic|33;Dark Adriatic Metallic|39;White|40;Black|41;Shale Metallic|46;Light Beige Metallic|57;Gunmetal Metallic|87;Medium Garnet Red Metallic|72;Dark Polo Green Metallic|91")
_at("Cadillac", [Cible("Seville", "K-body")], 1995, _AT.format("cadillac", 1995, "seville"),
    "Majestic Amethyst Metallic|111B;Dark Green Gray Metallic|18;Light Montana Blue Metallic|20;Medium Montana Blue Metallic|21;Dark Montana Blue Metallic|22;Light Driftwood Metallic|33;Dark Adriatic Metallic|39;White|40;Black|41;Shale Metallic|46;Light Beige Metallic|57;Mocha Metallic|60;Medium Garnet Red Metallic|72;Dark Cherry Metallic|77;Bright Red|81;Red Tint Coat Metallic|86;Gunmetal Metallic|87;Dark Polo Green Metallic|91;Dark Calypso Green Metallic|92;White Diamond|93")
_at("Chevrolet", [Cible("Caprice", "Caprice IV")], 1993, _AT.format("chevrolet", 1993, "caprice"),
    "Light Gray Metallic|14;Dark Green Gray Metallic|18;Adriatic Blue Metallic|30;Light Driftwood Metallic|33;Medium Garnet Red Metallic|72;Dark Cherry Metallic|77;Purple Pearl|91;Michigan Blue|G4W;Summit White|GAZ;Black|GBA;Ultra Silver Metallic|WA8867")
_at("Oldsmobile", [Cible("Alero", "N-body 1999")], 1999, _AT.format("oldsmobile", 1999, "alero"),
    "Galaxy Silver Metallic|12;Bright White|16;Silvermist Metallic|17;Opal Blue Metallic|24;Medium Gulf Blue Metallic|26;Black Sapphire Metallic|28;Light Driftwood Metallic|33;Manta Green Metallic|37;Black|41;Olympic White|50;Auburn Nightmist Metallic|52;Gold Metallic|60;Redfire Metallic|72;Victory Red|74;Dark Bronzemist Metallic|76;Dark Cherry Metallic|77;Bright Red|81;Dark Mulberry Metallic|89")
_at("Cadillac", [Cible("Eldorado", "E-body")], 1995, _AT.format("cadillac", 1995, "eldorado"),
    "Majestic Amethyst Metallic|111B;Dark Green Gray Metallic|18;Light Montana Blue Metallic|20;Medium Montana Blue Metallic|21;Dark Montana Blue Metallic|22;Light Driftwood Metallic|33;Dark Adriatic Metallic|39;White|40;Black|41;Shale Metallic|46;Light Beige Metallic|57;Mocha Metallic|60;Medium Garnet Red Metallic|72;Dark Cherry Metallic|77;Bright Red|81;Red Tint Coat Metallic|86;Gunmetal Metallic|87;Dark Polo Green Metallic|91;Dark Calypso Green Metallic|92;White Diamond|93")
_at("Cadillac", [Cible("Allanté", "Allanté")], 1990, _AT.format("cadillac", 1990, "allante"),
    "Silver Metallic|30;Champagne Metallic|38;White|40;Black|41;Burgundy Metallic|43;Allante Red|47;Light Blue Metallic|49")
_at("Oldsmobile", [Cible("Cutlass Supreme", "W-body")], 1992, _AT.format("oldsmobile", 1992, "cutlass-supreme"),
    "Bright White|16;Black Sapphire Metallic|28;White|40;Black|41;Bright Aqua Metallic|43;Medium Malachite Metallic|44;Medium Garnet Red Metallic|72;Medium Quasar Metallic|80;Bright Red|81;Gunmetal Metallic|87")
_at("Oldsmobile", [Cible("Intrigue", "W-body 1998")], 2000, _AT.format("oldsmobile", 2000, "intrigue"),
    "Galaxy Silver Metallic|12;Bright White|16;Silvermist Metallic|17;Medium Gulf Blue Metallic|26;Regal Blue Metallic|27;Black Sapphire Metallic|28;Light Driftwood Metallic|33;Dark True Green Metallic|34;Black|41;Light Sandrift Metallic|49;Dark Toreador Metallic|51;Auburn Nightmist Metallic|52;Light Toreador Metallic|53;Jasper Green Metallic|56;Gold Metallic|60;Torch Red|70;Redfire Metallic|72;Victory Red|74;Dark Bronzemist Metallic|76;Bright Red|81")
_at("Oldsmobile", [Cible("Silhouette", "U-body")], 1993, _AT.format("oldsmobile", 1993, "silhouette"),
    "Light Gray Metallic|14;Bright White|16;Black Sapphire Metallic|28;Light Driftwood Metallic|33;White|40;Black|41;Bright Aqua Metallic|43;Medium Malachite Metallic|44;Canyon Yellow|55;Medium Garnet Red Metallic|72;Dark Cherry Metallic|77;Gunmetal Metallic|87;Purple Pearl|91;Neon Blue Metallic|WA9614")
_at("Chevrolet", [Cible("Cavalier", "J-body II")], 1991, _AT.format("chevrolet", 1991, "cavalier"),
    "White|11;Silver Metallic|12;Medium Gray Metallic|15;Light Sapphire Blue Metallic|22;Bright Blue Metallic|24;Dark Sapphire Blue Metallic|29;Light Camel Metallic|67;Autumn Maple Metallic|89;Olympic White|GAZ;Black|GBA;Bright Red|WA8774;Ultra Silver Metallic|WA8867")
_at("Plymouth", [Cible("Neon", "PL", "2")], 2000, _AT.format("plymouth", 2000, "neon"),
    "Black|DX8;Patriot Blue Pearl|PB7;Deep Amethyst Pearl|PCN;Salsa Red Pearl|PE5;Inferno Red Pearl|PEL;Forest Green Pearl|PG8;Shale Green Metallic|PGR;Cinnamon Glaze Metallic|PLB;Deep Cranberry Pearl|PMT;Flame Red|PR4;Bright Silver Metallic|PS2;Champagne Pearl|PTE;Stone White|PW1;Bright White|PW7")
_at("Buick", [Cible("Riviera", "E-body 1986")], 1988, _AT.format("buick", 1988, "riviera"),
    "Silver Metallic|13;Black Sapphire Metallic|28;Black|41;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76;Gunmetal Metallic|87;White Diamond|93;Light Antelope Firemist Metallic|95")
_at("Buick", [Cible("LeSabre", "H-body 1986")], 1988, _AT.format("buick", 1988, "lesabre"),
    "Silver Metallic|13;Light Sapphire Blue Metallic|22;Black Sapphire Metallic|28;Black|41;Light Beechwood Metallic|62;Medium Beechwood Metallic|69;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76")
_at("Cadillac", [Cible("Fleetwood", "D-body")], 1994, _AT.format("cadillac", 1994, "fleetwood"),
    "Dark Calypso Green Metallic|115A;Light Adriatic Metallic|121A;Light Gray Metallic|14;Dark Green Gray Metallic|18;Adriatic Blue Metallic|30;Light Driftwood Metallic|33;Dark Adriatic Metallic|39;White|40;Black|41;Medium Taupe Metallic|63;Medium Garnet Red Metallic|72;Dark Cherry Metallic|77;Purple Pearl|91")
_at("Chrysler", [Cible("Imperial", "Y-body")], 1991, _AT.format("chrysler", 1991, "imperial"),
    "Dark Quartz Gray Metallic|HD8;Black|DX8;White Knuckle|GW7;Midnight Blue Metallic|HB8;Light Mahogany Metallic|JH6;Medium Blue-Gray Metallic|PB5;Diamond Blue Metallic|PC1;Dark Mahogany Metallic|PH8;Dusty Rose Metallic|PM7;Black Cherry Metallic|PM9;Dark Silver Metallic|PS7;Charcoal Metallic|PS8;Light Champagne Metallic|PV4")
_at("Mercury", [Cible("Cougar", "1983")], 1985, _AT.format("mercury", 1985, "cougar"),
    "Silver Metallic|13;Medium Charcoal Metallic|1B;Light Charcoal|1M;Oxford Gray|1U;Medium Canyon Red Metallic|2A;Midnight Canyon Red Metallic|2C;Light Canyon Red|2E;Midnight Canyon Red|2J;Maroon|2L;Jalapeno Red|2R;Dark Blue Metallic|3L;Pastel Regatta Blue|3M;Pastel Regatta Blue Metallic|3S;Midnight Regatta Blue|3U;Light Regatta Blue Metallic|3V;Medium Regatta Blue Metallic|3Y;Dark Teal Metallic|4A;Light Sage Metallic|4B;Medium Sage Metallic|4C;Dark Sage|4E;Aegean Metallic|4G;Dark Slate Metallic|4M;Medium Dark Fire Red|51;Light Wheat|6C;Bright Yellow|6N;Spinnaker Blue|7A;Dark Sable|81;Medium Sand Beige|86;Sand Beige|8L;Light Desert Tan|8Q;Medium Sand Beige Metallic|8U;Dark Sable Metallic|8Y;Black|YO")
_at("Lincoln", [Cible("Town Car", "Panther", "1")], 1985, _AT.format("lincoln", 1985, "town-car"),
    "Midnight Canyon Red|2J;Maroon|2L;Medium Canyon Red Metallic|2M;Dark Canyon Red Metallic|2T;Midnight Wine|2W;Midnight Regatta Blue Metallic|3B;Pastel Regatta Blue Metallic|3S;Medium Regatta Blue Metallic|3Y;Light Sage Metallic|4B;Medium Sage Metallic|4C;Medium Rosewood Metallic|56;Dark Rosewood Metallic|57;Light Wheat|6C;Light Sandalwood Metallic|8H;Light Desert Tan|8Q;Medium Sand Beige Metallic|8U;Dark Sable Metallic|8W;Sandalwood Metallic|8Z;Black|YO")
_GM88 = "Black|19;Light Sapphire Blue Metallic|22;Black Sapphire Metallic|28;White|40;Dark Garnet Metallic|76;Gunmetal Metallic|87;Dark Polo Green Metallic|91;White Diamond|93;Light Antelope Firemist Metallic|95;Dark Slate Metallic|99"
_at("Cadillac", [Cible("Seville", "K-body 1986")], 1988, _AT.format("cadillac", 1988, "seville"), _GM88)
_at("Cadillac", [Cible("Eldorado", "E-body 1986")], 1988, _AT.format("cadillac", 1988, "eldorado"), _GM88)
_at("Cadillac", [Cible("DeVille", "C-body")], 1988, _AT.format("cadillac", 1988, "deville"), _GM88 + ";Medium Flax|33")
_at("Dodge", [Cible("Shadow", "P-body")], 1992, _AT.format("dodge", 1992, "shadow"),
    "Glamour Turquoise Metallic|KQ2;Black|DX8;Black Cherry Pearl|FM9;White Knuckle|GW7;Blue Satin Glow Metallic|KBD;Banzai Blue Metallic|KC3;Radiant Fire|KRB;Light Champagne Metallic|KV4;Silver Quartz Metallic|LDA;Aqua Metallic|LQE;Driftwood Satin Metallic|MFA;Emerald Green Metallic|PGF;Raspberry Red Metallic|PM3")
_at("Chevrolet", [Cible("Beretta", "L-body")], 1993, _AT.format("chevrolet", 1993, "beretta"),
    "Light Gray Metallic|14;Dark Green Gray Metallic|18;Light Sapphire Blue Metallic|22;Adriatic Blue Metallic|30;Bright Aqua Metallic|43;Medium Malachite Metallic|44;Medium Garnet Red Metallic|72;Black Rose Metallic|73;Medium Quasar Metallic|80;Gunmetal Metallic|87;Black|GBA;Bright White|GCD;White|WA8554;Bright Red|WA8774;Silver Metallic|WA9021")
_at("Chevrolet", [Cible("Corsica", "L-body")], 1993, _AT.format("chevrolet", 1993, "corsica"),
    "Light Gray Metallic|14;Dark Green Gray Metallic|18;Light Sapphire Blue Metallic|22;Adriatic Blue Metallic|30;Bright Aqua Metallic|43;Medium Malachite Metallic|44;Medium Garnet Red Metallic|72;Black Rose Metallic|73;Medium Quasar Metallic|80;Gunmetal Metallic|87;Black|GBA;Bright White|GCD;White|WA8554;Bright Red|WA8774;Silver Metallic|WA9021")
_at("Plymouth", [Cible("Reliant", "K-body")], 1985, _AT.format("plymouth", 1985, "reliant"),
    "Garnet Metallic|CR6;Mink Brown Metallic|CT6;Crimson Red|DM6;Cream|DT3;Gold Dust Metallic|DT4;White|DW2;Charcoal Metallic|PA5;Nightwatch Blue|PB9;Glacier Blue Metallic|PC4;Spice Metallic|PK7")
_at("Buick", [Cible("Skylark", "N-body 1985")], 1987, _AT.format("buick", 1987, "skylark"),
    "Silver Metallic|13;Light Sapphire Blue Metallic|22;Medium Sapphire Blue Metallic|27;Black|41;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76")
_at("Cadillac", [Cible("Brougham", "D-body 1987")], 1990, _AT.format("cadillac", 1990, "brougham"),
    "Light Sapphire Blue Metallic|22;Black Sapphire Metallic|28;White|40;Black|41;Dark Antelope Metallic|51;Gunmetal Metallic|87;Light Antelope Firemist Metallic|95")
_at("Mercury", [Cible("Sable", "Sable")], 1993, _AT.format("mercury", 1993, "sable"),
    "Twilight Blue Metallic|7F;Electric Current Red Metallic|EG;Oxford White|YO;Medium Mocha Metallic|DC;Mocha Frost Metallic|DD;Dark Cranberry Metallic|ER;Medium Cranberry Metallic|EX;Medium Aubergine Metallic|GA;Medium Royal Blue Metallic|LA;Clear Blue Frost Metallic|MD;Medium Seafoam Metallic|NC;Deep Jewel Green Metallic|PA;Ebony|UA;Medium Opal Metallic|WC;Ultra Red|WH;Black|YC;Medium Titanium Metallic|YG;Silver Metallic|YN")
_at("Chrysler", [Cible("New Yorker", "C-body")], 1992, _AT.format("chrysler", 1992, "new-yorker"),
    "Medium Blue Satin Metallic|KBF;Dark Silver Metallic|KS7;Teal Metallic|LP5;Dark Quartz Gray Metallic|HD8;Black|DX8;White Knuckle|GW7;Midnight Blue Metallic|HB8;Silver Quartz Metallic|LDA;Radiant Fire Metallic|LRF;Driftwood Satin Metallic|MFA;Diamond Blue Metallic|PC1;Beryl Green Metallic|PG6;Black Cherry Metallic|PM9;Light Champagne Metallic|PV4")
_at("Buick", [Cible("Electra", "C-body")], 1989, _AT.format("buick", 1989, "electra"),
    "Silver Metallic|13;Light Sapphire Blue Metallic|22;Black Sapphire Metallic|28;Black|41;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76;Light Antelope Firemist Metallic|95")
_at("Mercury", [Cible("Marquis", "1983")], 1985, _AT.format("mercury", 1985, "marquis"),
    "Silver Metallic|13;Medium Charcoal Metallic|1B;Light Charcoal|1M;Oxford Gray|1U;Medium Canyon Red Metallic|2A;Midnight Canyon Red Metallic|2C;Light Canyon Red|2E;Midnight Canyon Red|2J;Maroon|2L;Jalapeno Red|2R;Dark Blue Metallic|3L;Pastel Regatta Blue|3M;Pastel Regatta Blue Metallic|3S;Midnight Regatta Blue|3U;Light Regatta Blue Metallic|3V;Medium Regatta Blue Metallic|3Y;Dark Teal Metallic|4A;Light Sage Metallic|4B;Medium Sage Metallic|4C;Dark Sage|4E;Aegean Metallic|4G;Dark Slate Metallic|4M;Medium Dark Fire Red|51;Light Wheat|6C;Bright Yellow|6N;Spinnaker Blue|7A;Dark Sable|81;Medium Sand Beige|86;Sand Beige|8L;Light Desert Tan|8Q;Medium Sand Beige Metallic|8U;Dark Sable Metallic|8Y;Black|YO")
_at("Oldsmobile", [Cible("88", "H-body")], 1990, _AT.format("oldsmobile", 1990, "88"),
    "Linen White|12;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Sapphire Blue Metallic|26;Dark Sapphire Blue Metallic|29;White|40;Copper Beige|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Autumn Maple Metallic|74;Spectra Red|75;Dark Maple Metallic|79;Forest Green Metallic|WA7964;Medium Slate Metallic|85;Antelope Beige|86;Medium Sapphire Blue Firemist Metallic|WA8993;Gunmetal Metallic|WA9243;Bright Blue Metallic|WA9346;Black Sapphire Metallic|98;Medium Garnet Red Metallic|WA8979")
_at("Oldsmobile", [Cible("98", "C-body")], 1989, _AT.format("oldsmobile", 1989, "98"),
    "Linen White|12;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Pearl Gray|17;Light Sapphire Blue Metallic|26;Dark Sapphire Blue Metallic|29;Copper Beige|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Dark Antelope Metallic|67;Brilliant Red|73;Medium Garnet Red Metallic|75;Medium Rosewood Metallic|78;Dark Red Metallic|79;Forest Green Metallic|WA7964;Light Rosewood Metallic|80;Antelope Beige|86;Medium Sapphire Blue Firemist Metallic|WA8993;Gunmetal Metallic|WA9243;Bright Blue Metallic|WA9346;Black Sapphire Metallic|98")
_at("Pontiac", [Cible("Grand Am", "N-body")], 1990, _AT.format("pontiac", 1990, "grand-am"),
    "Bright White|10U;White|11;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Blue Metallic|22U;Medium Maui Blue Metallic|23;Bright Blue Metallic|24C;Light Sapphire Blue Metallic|26;Sedona Tan|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Light Chestnut Metallic|61;Camel Titanium Metallic|65;Torch Red|70;Spectra Red|75;Medium Slate Metallic|85;Gunmetal Metallic|WA9243;Flame Red Metallic|WA9535;Medium Garnet Red Metallic|WA8979")
_at("Pontiac", [Cible("Grand Am", "N-body 1999")], 2000, _AT.format("pontiac", 2000, "grand-am"),
    "Galaxy Silver Metallic|12;Silver Metallic|13S;Bright White|16;Silvermist Metallic|17;Medium Gulf Blue Metallic|26;Black Sapphire Metallic|28;Navy Blue Metallic|WA353E;Light Driftwood Metallic|33;Green Metallic|35;Black|41;Light Sandrift Metallic|49;Auburn Nightmist Metallic|52;Light Toreador Metallic|53;Gold Metallic|60;Redfire Metallic|72;Dark Bronzemist Metallic|76;Bright Red|81")
_at("Oldsmobile", [Cible("Cutlass Calais", "N-body")], 1989, _AT.format("oldsmobile", 1989, "cutlass-calais"),
    "Linen White|12;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Pearl Gray|17;Light Sapphire Blue Metallic|26;Dark Sapphire Blue Metallic|29;Copper Beige|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Dark Antelope Metallic|67;Brilliant Red|73;Medium Garnet Red Metallic|75;Medium Rosewood Metallic|78;Dark Red Metallic|79;Forest Green Metallic|WA7964;Light Rosewood Metallic|80;Antelope Beige|86;Medium Sapphire Blue Firemist Metallic|WA8993;Gunmetal Metallic|WA9243;Bright Blue Metallic|WA9346;Black Sapphire Metallic|98")
_at("Jeep", [Cible("CJ-8 Scrambler", "CJ-8")], 1983, _AT.format("jeep", 1983, "cj8"),
    "Sherwood Green Metallic|1C;Copper Brown Metallic|1E;Deep Maroon Metallic|1K;Mist Silver Metallic|2A;Slate Blue Metallic|2C;Deep Night Blue|2D;Jamaican Beige|2J;Almond Beige|3A;Sebring Red|3B;Garnet Metallic|3C;Olympic White|9B;Forest Green|FE;Olive Drab|FH;Dark Brown Metallic|OM")
_at("Oldsmobile", [Cible("Bravada", "S-body")], 1993, _AT.format("oldsmobile", 1993, "bravada"),
    "Linen White|12;Light Gray Metallic|14;Lamp Black|19;Bright Teal|25;Black|41;Medium Green Metallic|45;Dark Blue Metallic|47;Dark Red|48;Standard Red|WA7475;Dark Cherry Metallic|77;Forest Green Metallic|WA7964;Medium Gray Metallic|90;Dove Gray|WA9017;Khaki|WA9087;Bright Teal Metallic|WA9794;Black Sapphire Metallic|98")
_at("AMC", [Cible("Eagle", "Eagle")], 1985, _AT.format("amc", 1985, "eagle"),
    "Mist Silver Metallic|2A;Deep Night Blue|2D;Almond Beige|3A;Sebring Red|3B;Garnet Metallic|3C;Sterling Metallic|3D;Autumn Brown Metallic|4A;Mocha Brown Metallic|4B;Champagne Metallic|4D;Florentine Gold Metallic|4J;Adriatic Blue Metallic|4L;Charcoal Metallic|4M;Light Blue Metallic|5A;Medium Green Metallic|5B;Red Metallic|5C;Dark Honey Metallic|5D;Dark Brown Metallic|5E;Medium Blue Metallic|5H;Dark Blue Metallic|5J;Olympic White|9B;Orange Bronze Metallic|AD;Blue Metallic|AH;Classic Black|P1")
_at("Cadillac", [Cible("Seville", "G-body")], 2000, _AT.format("cadillac", 2000, "seville"),
    "Light Medici Red Metallic|06;Galaxy Silver Metallic|12;Dark Green Gray Metallic|18;Stealth Gray|30A;White|40;Black|41;Medium Red Metallic|44;Light Bronzemist Metallic|54;Medium Blue Metallic|55;Gold Firemist Metallic|60;Dark Blue Metallic|62;Dark Bronzemist Metallic|76;Red Tint Coat Metallic|86;Gunmetal Metallic|87;Dark Polo Green Metallic|91;White Diamond|93")
_at("Eagle", [Cible("Summit", "Summit")], 1992, _AT.format("eagle", 1992, "summit"),
    "Medium Quartz Metallic|A16;Light Spectrum Blue Metallic|B32;Normandie Blue Metallic|B42;Peacock Green|B60;Twilight Blue Metallic|B76;Charcoal Gray Metallic|H52;Grace Silver Metallic|H84;Katani Red Metallic|R25;Bluish Red Metallic|R65;Monaco Red|R82;Radiant Fire Red|R87;Wheat Beige Metallic|S22;Light Turquoise Metallic|T13;Sophia White|W09;Bright White|W12;Lamp Black|X94")
_at("Pontiac", [Cible("Grand Prix", "W-body")], 1990, _AT.format("pontiac", 1990, "grand-prix"),
    "Bright White|10U;White|11;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Blue Metallic|22U;Medium Maui Blue Metallic|23;Bright Blue Metallic|24C;Light Sapphire Blue Metallic|26;Sedona Tan|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Light Chestnut Metallic|61;Camel Titanium Metallic|65;Torch Red|70;Spectra Red|75;Medium Slate Metallic|85;Gunmetal Metallic|WA9243;Flame Red Metallic|WA9535;Medium Garnet Red Metallic|WA8979")
_at("Oldsmobile", [Cible("Toronado", "E-body 1986")], 1992, _AT.format("oldsmobile", 1992, "toronado"),
    "Dark Green Gray Metallic|18;Black Sapphire Metallic|28;White|40;Black|41;Canyon Yellow|55;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76;Bright Red|81;Gunmetal Metallic|87;White Diamond|93")
_at("Saturn", [Cible("L-Series", "L-Series")], 2000, _AT.format("saturn", 2000, "ls") + " ; " + _AT.format("saturn", 2001, "l-series"),
    "Dark Blue Pearl|19;Black|41;Silver Blue Metallic|42;Dark Red Metallic|51;Medium Gold Metallic|60;Galaxy Silver Metallic|12;White|40")
_at("Oldsmobile", [Cible("Touring Sedan", "C-body")], 1989, _AT.format("oldsmobile", 1989, "98"),
    "Linen White|12;Silver Metallic|12C;Black Metallic|14;Medium Gray Metallic|15;Light Pearl Gray|17;Light Sapphire Blue Metallic|26;Dark Sapphire Blue Metallic|29;Copper Beige|52;Light Beechwood Metallic|57;Dark Beechwood Metallic|59;Dark Antelope Metallic|67;Brilliant Red|73;Medium Garnet Red Metallic|75;Medium Rosewood Metallic|78;Dark Red Metallic|79;Forest Green Metallic|WA7964;Light Rosewood Metallic|80;Antelope Beige|86;Medium Sapphire Blue Firemist Metallic|WA8993;Gunmetal Metallic|WA9243;Bright Blue Metallic|WA9346;Black Sapphire Metallic|98")

# --- Fiat Uno (146) : listes du manuel d'atelier Fiat UK citées sur fiatforum.com ---
_UNO_SRC = "https://www.fiatforum.com/threads/which-grey.170802/ (liste tirée du manuel d'atelier Fiat UK Uno, citée par un membre)"
_UNO_VERIF = "liste de forum sans années ni série précisées"
def _uno(liste, cibles, annees, rem):
    for nom, code, teinte, fin in liste:
        COULEURS.append(Couleur(marque="Fiat", code=code, nom=nom, teinte=teinte, finition=fin,
                                cibles=cibles, source=_UNO_SRC, annees=annees, remarques=rem,
                                a_verifier=[_VERIF, _UNO_VERIF]))
_uno([("Red", "181", "rouge", "unie"), ("Corfu White", "224", "blanc", "unie"), ("Ivory", "252", "creme", "unie"),
      ("Night Green", "383", "vert_bouteille", "unie"), ("Lord Blue", "438", "bleu_fonce", "unie"),
      ("Dark Ivory", "569", "beige", "unie"), ("Black", "601", "noir", "unie"),
      ("Aquamarine", "203", "turquoise", "metallisee"), ("Dark Blue", "452", "bleu_fonce", "metallisee"),
      ("Light Blue", "489", "bleu_clair", "metallisee"), ("Light Grey", "620", "gris_clair", "metallisee"),
      ("Quartz Grey", "639", "gris", "metallisee"), ("Brown", "849", "marron", "metallisee")],
     [Cible("Uno", "146", "1")], (1983, 1989), "Liste « Non-Turbo Uno Colours » ; code de Lord Blue incertain (438 ou 481).")
_uno([("Racing Red", "112", "rouge", "unie"), ("Corfu White", "224", "blanc", "unie"), ("Black", "601", "noir", "unie"),
      ("Dark Blue", "452", "bleu_fonce", "metallisee"), ("Juniper", "461", "vert", "metallisee"),
      ("Quartz Grey", "639", "gris", "metallisee"), ("Slate Grey", "681", "gris_anthracite", "metallisee"),
      ("Grey", "683", "gris", "metallisee")],
     [Cible("Uno", "146", variantes="(?i)turbo")], (None, None), "Liste « Turbo Uno Colours ».")

# --- Peugeot 405 ph1 : nuancier Peugeot 1989 (marchés Australie / USA) d'uniquecarsandparts ---
_P89_SRC = "https://uniquecarsandparts.com.au/colour_swatch_peugeot_1989"
for _nom, _code, _te, _fin, _a in [
        ("Sahara Beige Poly", "M1CJ", "beige", "metallisee", (1987, 1989)),
        ("Rouge Plaisir Poly", "M1JP", "rouge_fonce", "metallisee", (1989, 1989)),
        ("Glacier Blue Poly", "M1LG", "bleu_clair", "metallisee", (1987, 1989)),
        ("Delft Blue Poly", "M1PK", "bleu", "metallisee", (1987, 1989)),
        ("Gray Poly", "M1TA", "gris", "metallisee", (1989, 1989)),
        ("Silver Poly", "M1TQ", "argent", "metallisee", (1987, 1989)),
        ("White", "P0WT", "blanc", "unie", (1987, 1989)),
        ("Andalou Red", "P3JZ", "rouge", "unie", (1988, 1989)),
        ("Vallelunga Red", "P3KB", "rouge", "metallisee", (1988, 1989)),
        ("Blue Calypso", "P3MU", "bleu", "unie", (1988, 1989)),
        ("Black", "P3XY", "noir", "unie", (1987, 1989))]:
    COULEURS.append(Couleur(marque="Peugeot", code=_code, nom=_nom, teinte=_te, finition=_fin,
                            cibles=[Cible("405", "15B", "1")], source=_P89_SRC, annees=_a,
                            remarques="Nuancier Peugeot 1989 pour l'Australie / les USA (sans modèle indiqué ; 405 et 505 au catalogue). Vallelunga appelé « Poly » dans le 2e tableau.",
                            a_verifier=[_VERIF, "nuancier de marché export, modèle non précisé"]))
_at("Alfa Romeo", [Cible("164", "164")], 1991, _AT.format("alfa-romeo", 1991, "164"),
    "Bianco Freddo|025;Alfa Red|130;Bordeaux Metallic|146;Arctic White|024;Midnight Jade Green Metallic|364;Dark Blue Metallic|477;Argento Silver Metallic|676;Anthracite Gray Metallic|776;Mediterranean Blue Metallic|945")
_at("Alfa Romeo", [Cible("164", "164")], 1995, _AT.format("alfa-romeo", 1995, "164"),
    "Nero|601;Grigio Lothar Metallic|642;Grigio Dakar Metallic|643;Grigio Nuvola Metallic|644")
_at("Nissan", [Cible("Micra", "K10")], 1988, _AT.format("nissan", 1988, "micra"),
    "Mint White|002;Silver Metallic|006;Regatta Red|013;Blue Mist Metallic|106;Super White|326;Dark Red Metallic|329;Thunder Black|505;Hot Red|526;Vail White|531;Black Granite Metallic|532;Silver Frost Metallic|549;Black Blue Metallic|826")
_at("Nissan", [Cible("Cherry", "N12")], 1985, _AT.format("nissan", 1985, "pulsar"),
    "Blue Mist Metallic|106;Cadet Blue Metallic|109;Mint White|002;Medium Pewter Metallic|215;Yellow Beige Metallic|226;Super White|326;Bright Blue Metallic|426;Thunder Black|505")
_at("Mazda", [Cible("Mazda 121", "DA")], 1990, _AT.format("ford", 1990, "festiva"),
    "Black|YC;Spring Violet Pearl|459;Bright Blue Metallic|424;Pop Yellow|A4;Hot Red|E5;Surf Blue|M4;White|Y8")
_at("Hyundai", [Cible("Pony", "X2")], 1986, _AT.format("hyundai", 1986, "pony"),
    "Ambassador Blue|AB;Astro Grey Metallic|AG;Dark Red Metallic|DR;Galaxy Blue Metallic|GB;Ginger Copper Metallic|GC;Platinum Metallic|GT;Ivory Yellow|IY;Jamaica Blue|JB;Jade Mist|JM;Light Blue Metallic|LB;Light Gray|LG;White|LT;Ocean Blue Metallic|OB;Silver Metallic|PS;Beige Metallic|QG;Red|RR")
_at("Nissan", [Cible("Prairie", "M10")], 1986, _AT.format("nissan", 1986, "stanza"),
    "Mint White|002;French Beige Metallic|029;Blue Mist Metallic|106;Cadet Blue Metallic|109;Light Pewter Metallic|210;Light Blue Metallic|229;Dark Blue Metallic|232;Super White|326;Blue Gray Metallic|327;Dark Red Metallic|329;Dark Gray Metallic|463;Bright Red|465;Thunder Black|505;Vail White|531")
_at("Lotus", [Cible("Elan", "M100")], 1991, _AT.format("lotus", 1991, "elan"),
    "Steel Blue Metallic|A59;Norfolk Mustard|A64;Pacific Blue Metallic|A68;New British Racing Green|B04;New British Racing Green Metallic|B37")

# --- Sources européennes diverses (club / vendeur), via un helper générique ---
def _src(marque, cibles, url, verif, lignes, annees=(None, None), rem=""):
    """lignes : 'Nom|code|finition' séparés par ';' (finition : unie/metallisee/nacree)."""
    vus = set()
    for l in lignes.split(";"):
        nom, code, fin = (l.split("|") + ["", ""])[:3]
        if code in vus:
            continue
        vus.add(code)
        COULEURS.append(Couleur(marque=marque, code=code, nom=nom, teinte=_t(nom) or "autre",
                                finition=fin or "non_precisee", cibles=cibles, source=url, annees=annees,
                                remarques=rem, a_verifier=[_VERIF, verif]))

# MGF : liste du MGF Register (club), sans années ; on écarte les teintes « Monogram » (programme de personnalisation des années 2000).
_src("MG", [Cible("MG TF", "MGF")], "https://www.mgfregister.org/paint%20codes.pdf",
     "liste de club MGF/TF sans années ni distinction MGF/TF",
     "Raven Black|AAD|unie;Crystal White|BAB|nacree;Frost White|BAD|unie;Storm Grey|CAA|metallisee;Platinum Silver|CAF|metallisee;"
     "Graphite Grey|CAJ|metallisee;Nightfire Red|CAQ|nacree;Mulberry|CDM|nacree;Copper Leaf Red|CDX|nacree;Firefrost Red|CEF|nacree;"
     "Solar Red|CMU|unie;Morello|CMV|nacree;Flame Red|COF|unie;Intense Blue|DAC|metallisee;Oceana Blue|DAG|metallisee;"
     "Volcano|EAC|nacree;Scorched Red|EAF|unie;Trophy Yellow|FAR|unie;Racing Green|GAE|metallisee;Calypso Gold|GDH|nacree;"
     "Sienna Gold|GUF|nacree;British Racing Green (metallic)|HAM|metallisee;British Racing Green (pearl)|HFF|nacree;"
     "Alumina Green|HFH|metallisee;Le Mans Green|HFN|metallisee;Goodwood Green|HQM|nacree;Wedgewood Blue|JBH|nacree;"
     "Hawaiian Blue|JFK|metallisee;Royal Blue|JFM|nacree;Bermuda Blue|JFR|metallisee;Trophy Blue|JFV|nacree;Tahiti Blue|JRJ|nacree;"
     "Amaranth|KMN|nacree;Anthracite|LQW|metallisee;Starlight Silver|MBB|metallisee;White Diamond|NAL|unie;Old English White|NNX|unie;Black|PAK|unie",
     rem="Liste MGF/TF confondues (1995-2011) : certaines teintes peuvent ne concerner que la TF.")
# Rover 800 (R17, 1992-99) : teintes vendues en retouche « All models » par Rimmer Bros.
_src("Rover", [Cible("800", "R17")], "https://rimmerbros.com/ItemList--Rover-800-Touch-Up-Paint--m-29915",
     "liste de vendeur de retouche « All models », sans années",
     "White Gold|GMK|metallisee;Oxford Blue|JSJ|unie;White Gold 2|GMN|metallisee;Zircon Silver|MUM|metallisee;Midnight Blue|JQW|nacree;"
     "British Racing Green|HNA|metallisee;Tahiti Blue|JRJ|nacree;Flame Red|COF|unie")

# Twingo I (collection 1, 1993) : quatre teintes de lancement, sans blanc ; codes non trouvés.
for _nom, _te in [("Bleu Outremer", "bleu"), ("Rouge Corail", "rouge"), ("Vert Coriandre", "vert"), ("Jaune Indien", "jaune")]:
    COULEURS.append(Couleur(marque="Renault", code="", nom=_nom, teinte=_te, finition="unie",
                            cibles=[Cible("Twingo", "C06", "1")],
                            source="https://www.largus.fr/actualite-automobile/renault-les-debuts-des-couleurs-et-matieres-10601405.html ; https://en.wikipedia.org/wiki/Renault_Twingo",
                            annees=(1993, 1994),
                            remarques="Teintes de lancement de la Twingo (1993) ; la gamme s'est élargie ensuite (collection 2 : teintes métallisées).",
                            a_verifier=["code peinture non trouvé", "finition supposée unie (teintes pastel de lancement)"]))

# --- Audi Sport quattro (1984-85, 214 ex.) : 4 teintes catalogue + noir (2 ex. sur commande) ---
_SQ_SRC = ("https://supercarnostalgia.com/blog/audi-quattro-sport ; https://curbsideclassic.com/auto-biography/classic-drive-1984-audi-sport-quattro-i-drove-my-hero ; "
           "https://www.zwischengas.com/en/news/30-Jahre-Sport-quattro-Sonderausstellung-im-Audi-museum-mobile.html ; "
           "codes : https://www.paintscratch.com/touch_up_paint/Audi/1985-Audi-Quattro.html , https://paintscratch.com/touch_up_paint/Audi/1984-Audi-Quattro.html")
for _nom, _code, _te, _rem in [
        ("Tornadorot / Tornado Red", "LY3D", "rouge", "128 exemplaires."),
        ("Alpinweiss / Alpine White", "L90E", "blanc", "48 exemplaires."),
        ("Kopenhagenblau / Copenhagen Blue", "", "bleu", "21 exemplaires ; code non trouvé."),
        ("Malachitgrün / Malachite Green", "LY6A", "vert_bouteille", "15 exemplaires."),
        ("Schwarz / Black", "", "noir", "2 exemplaires seulement (commande spéciale : F. Piëch et W. Röhrl) ; code non précisé.")]:
    COULEURS.append(Couleur(marque="Audi", code=_code, nom=_nom, teinte=_te, finition="unie",
                            cibles=[Cible("Sport quattro", "Sport quattro")], source=_SQ_SRC, annees=(1984, 1985),
                            remarques="Teintes du Sport quattro de série (homologation Groupe B). " + _rem,
                            a_verifier=["codes repris de listes de vendeurs de retouche pour l'Audi quattro de la même époque"]))
_src("Rover", [Cible("600", "RH")], "https://rimmerbros.com/ItemList--Rover-600-Paint--m-2227",
     "liste de vendeur de retouche (incomplète, sans années)",
     "Zircon Silver|MUM|metallisee;Midnight Blue|JQW|nacree;Oxford Blue|JSJ|unie;White Gold 2|GMN|metallisee;British Racing Green|HNA|metallisee;"
     "Flame Red|COF|unie;Kinversand|EAB|metallisee;Midnight Blue (JVW)|JVW|nacree")
_src("Rover", [Cible("200", "R8"), Cible("400", "R8")], "https://rimmerbros.com/ItemList--Rover-200-400-to-95-Paint--m-2044",
     "liste de vendeur de retouche « Rover 200/400 jusqu'à 1995 » (incomplète, sans années)",
     "British Racing Green|HNA|metallisee;White Gold 2|GMN|metallisee;Tahiti Blue|JRJ|nacree;Polynesian Blue|UMG|metallisee;Ocean Blue|JRN|nacree;Flame Red|COF|unie")
