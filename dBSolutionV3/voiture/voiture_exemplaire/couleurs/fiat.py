# -*- coding: utf-8 -*-
"""
Fiat — listini officiels de Fiat Italia, publiés sur le site presse de Stellantis Italia
(media.stellantis.com/it-it/download-price-lists/…), tableau des « colori » ; le listino Grande Panda est une
copie du listino officiel publiée par missionline.it (signalé). Relus en décembre 2026.
Codes repris tels qu'imprimés :
  • 600 (listino del 1 dicembre 2026) : code d'option teinte à trois caractères (5CA, 52T…) ; le listino donne
    un second code pour la même teinte en bicolore toit noir (colonne « BICOLORE TETTO NERO ») → en remarque ;
  • 500e (listino del 1 agosto 2025) : le listino imprime deux codes par teinte (« 4H5 268 ») : le second, à trois
    chiffres, est le code peinture Fiat → code repris ; le premier (code d'option) → en remarque ;
  • Grande Panda (listino del 3 settembre 2025) : code à trois chiffres.
Finition : Pastello → unie ; Metallizzato → métallisée ; Grande Panda : le texte extrait ne relie pas les
teintes aux rubriques Pastello / Metallizzato → non précisée.
Rapprochement : 600 → STLA-S ; 500e → 332 ; Grande Panda → Smart Car.
"""
from . import Cible, Couleur

ST = "https://www.media.stellantis.com/it-it/download-price-lists/{}"
FIN = {"P": "unie", "M": "metallisee", "?": "non_precisee", "T": "tricouche", "X": "mate", "S": "speciale"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "600": ([Cible("600", "STLA-S")], ST.format(280), "Listino Fiat 600 del 1 dicembre 2026", 2026, [
        ("5DL", "Nero Cinema", "noir", "P", ""),
        ("5CA", "Bianco Gelato", "blanc", "P", "Bicolore toit noir : 5EZ."),
        ("5CB", "(RED)", "rouge", "P", "Bicolore toit noir : 5FA."),
        ("52T", "Arancio Sole", "orange", "M", "Teinte sans supplément ; bicolore toit noir : 5ZA."),
        ("52U", "Verde Mare", "vert", "M", "Bicolore toit noir : 5SH."),
        ("3YS", "Crema Cappuccino", "beige", "M", "Bicolore toit noir : 9LP."),
        ("5DN", "Azzurro Acqua", "bleu_clair", "M", "Bicolore toit noir : 5ZW."),
        ("AJ3", "Verde Mediterraneo", "vert", "M", "Seulement sur la dernière version du tableau ; bicolore toit noir : BCK."),
    ]),
    "500e": ([Cible("500e", "332")], ST.format(176), "Listino Fiat 500 elettrica del 1 agosto 2025", 2025, [
        ("878", "Amalfi Yellow", "jaune", "P", "Code d'option 5DN."),
        ("268", "Ice White", "blanc", "P", "Code d'option 4H5."),
        ("601", "Onyx Black", "noir", "P", "Code d'option 10N."),
        ("111", "RED Passion", "rouge", "P", "Code d'option 5CJ."),
        ("237", "Rose Gold", "rose", "M", "Code d'option 5CF."),
        ("230", "Ocean Green", "vert", "M", "Code d'option 5CE."),
        ("252", "Celestial Blue", "bleu_clair", "M", "Code d'option 5CD."),
    ]),
    "grande_panda": ([Cible("Grande Panda", "Smart Car")],
                     "https://www.missionline.it/wp-content/uploads/2025/09/fiatgrandepandalistino03settembre2025-68b7ed80893fe.pdf",
                     "Listino Fiat Grande Panda del 3 settembre 2025 (copie publiée par missionline.it)", 2025, [
        ("111", "Rosso Passione", "rouge", "?", ""), ("240", "Bianco Gelato", "blanc", "?", ""),
        ("368", "Azzurro Acqua", "bleu_clair", "?", ""), ("411", "Blu Lago", "bleu", "?", ""),
        ("507", "Giallo Limone", "jaune", "?", ""), ("533", "Nero Cinema", "noir", "?", ""),
        ("724", "Bronzo Luna", "bronze", "?", "Teinte sans supplément."),
    ]),
}

VERIF = {("500e", "252"): "Le listino nomme aussi 5CD « Bianco lunare » dans un second tableau."}

# --- Extension 2000+ (décembre 2026) : listini officiels plus anciens (site presse Stellantis Italie et Suisse) -----
CH = "https://www.media.stellantis.com/ch-it/download-price-lists/{}"
LISTES.update({
    "500x_334_1": ([Cible("500X", "334", "1")], "https://www.media.stellantis.com/uploads/it/2015/Listini/150902_Fiat_Listino_500X.pdf",
                   "Listino prezzi al pubblico Fiat 500X del 01/09/2015 (Fiat Italia)", 2015, [
        ("895", "Rosso Passione", "rouge", "P", "Teinte de série."), ("296", "Bianco Gelato", "blanc", "P", "Option 5CF."),
        ("601", "Nero Cinema", "noir", "P", "Option 5CF."), ("331", "Grigio Arte", "gris", "P", "Option 5CF."),
        ("348", "Grigio Argento", "argent", "M", "Option 210."), ("679", "Grigio Moda", "gris", "M", "Option 210."),
        ("888", "Blu Venezia", "bleu", "M", "Option 210."), ("399", "Bronzo Magnetico", "bronze", "M", "Option 210."),
        ("330", "Verde Toscana", "vert", "M", "Option 210."), ("831", "Rosso Amore", "rouge", "T", "Tristrato ; option 270."),
        ("824", "Giallo Amalfi", "jaune", "T", "Tristrato ; option 802 ; pas disponible au lancement."),
        ("400", "Bronzo Magnetico opaco", "bronze", "X", "Option 4H5."),
    ]),
    "500x_334_2": ([Cible("500X", "334", "2")], CH.format("124?v=1682585719"), "Listino Fiat 500X Svizzera del 25.09.2019", 2019, [
        ("231", "Beige Cappuccino", "beige", "P", "Teinte sans supplément."), ("601", "Nero Cinema", "noir", "P", ""),
        ("895", "Rosso Passione", "rouge", "P", ""), ("296", "Bianco Gelato", "blanc", "P", ""),
        ("176", "Rosso Sportivo", "rouge", "P", "Versions limitées."), ("565", "Grigio Argento", "argent", "M", ""),
        ("888", "Blu Venezia", "bleu", "M", ""), ("679", "Grigio Moda", "gris", "M", ""),
        ("019", "Verde Techno", "vert", "M", ""), ("731", "Blu Jeans", "bleu", "M", ""),
        ("018", "Blu Italia", "bleu", "M", ""), ("942", "Rosso Amore", "rouge", "M", ""),
        ("020", "Avorio Tristrato", "creme", "T", ""), ("149", "Verde Alpi", "vert", "X", "Teinte opaque mate."),
        ("994", "Blu Jeans opaco", "bleu", "X", ""),
    ]),
    "tipo_356_1": ([Cible("Tipo", "356", "1")], CH.format("167?v=1682588321"), "Listino Fiat Tipo 5 porte Svizzera del 04.12.2018", 2018, [
        ("249", "Bianco Gelato", "blanc", "P", ""), ("793", "Grigio Metropoli", "gris", "P", ""),
        ("444", "Bronzo Magnetico", "bronze", "M", ""),
        ("718", "Nero Cinema", "noir", "?", "Rangé parmi les métallisées par la lecture du tableau, à confirmer."),
        ("717", "Blu Mediterraneo", "bleu", "M", ""), ("716", "Rosso Amore", "rouge", "M", "Sans supplément sur S-Design."),
        ("612", "Grigio Maestro", "gris", "M", ""), ("695", "Grigio Colosseo", "gris", "M", ""),
        ("722", "Perla Sabbia", "beige", "M", "Teinte sans supplément."), ("651", "Verde Toscana", "vert", "M", ""),
        ("168", "Rosso Passione", "rouge", "?", "Rangé parmi les métallisées par la lecture du tableau, à confirmer."),
        ("487", "Blu Venezia", "bleu", "M", ""),
    ]),
    "panda_319": ([Cible("Panda", "319", "1")], CH.format("82?v=1682585263"), "Listino Fiat Panda Svizzera del 17.09.2019", 2019, [
        ("516", "Arancio Sicilia", "orange", "P", "Teinte de série."), ("785", "Grigio Moda", "gris", "P", ""),
        ("789", "Blu Giotto", "bleu", "P", ""), ("509", "Giallo Sole", "jaune", "P", ""),
        ("296", "Bianco Gelato", "blanc", "P", ""), ("078", "Rosso Amore", "rouge", "P", ""),
        ("601", "Nero Cinema", "noir", "P", ""), ("585", "Caffé", "marron", "M", ""),
        ("565", "Grigio Argento", "argent", "M", ""), ("581", "Grigio Colosseo", "gris", "M", ""),
        ("374", "Verde Toscana", "vert", "M", ""), ("567", "Blu Mediterraneo", "bleu", "M", ""),
        ("586", "Caffé matt", "marron", "X", ""),
    ]),
    "500_312_2": ([Cible("500", "312", "2")], CH.format("147?v=1682585775"),
                  "Preisliste Fiat 500 Schweiz vom 25.01.2018 ; code peinture à trois chiffres, code d'option en remarque", 2018, [
        ("735", "Carrara Grau", "gris", "P", "Option 5DL ; teinte sans supplément."), ("268", "Gelato Weiss", "blanc", "P", "Option 5CA."),
        ("111", "Passione Rot", "rouge", "P", "Option 5CJ."), ("552", "Corallo Rot", "rouge", "P", "Option 5DM."),
        ("166", "Lattementa Grün", "vert_clair", "P", "Option 74G."), ("876", "Vesuvio Schwarz", "noir", "M", "Option 5CE."),
        ("695", "Pompei Grau", "gris", "M", "Option 5DP."), ("866", "Opera Bordeaux", "rouge_fonce", "M", "Option 5DR."),
        ("372", "Colosseo Grau", "gris", "M", "Option 5DS."), ("687", "Dipinto di blu", "bleu", "M", "Option 5DT."),
        ("425", "Italia Blau", "bleu", "M", "Option 61Q ; MIRROR seulement."), ("227", "Ghiaccio Weiss", "blanc_nacre", "T", "Option 61P."),
        ("149", "Alpen-Grün Matt", "vert", "X", "Option 8CZ ; version S avec 6U9 seulement."),
    ]),
})

# --- Archives (décembre 2026) : prijslijsten Fiat Pays-Bas 2018 et listino Qubo Italie 2016 -----------------------
NL = "https://www.media.stellantis.com/nl-nl/download-price-lists/{}"
_NL_EXTR = "Lecture du PDF où codes et noms se décalent par endroits : appariement code ↔ nom à confirmer sur l'original."
LISTES.update({
    "500l_330_2": ([Cible("500L", "330", "2")], NL.format("8?v=1779806679"),
                   "Prijslijst Fiat 500L per 1 januari 2018 (Fiat Nederland) ; code peinture à trois chiffres, code d'option en remarque", 2018, [
        ("652", "Blu Denim", "bleu", "P", "Option 5CF ; bicolores 684 toit blanc (9LQ), 754 toit noir (9LT), 966 toit noir mat (9TX)."),
        ("268", "Bianco Gelato", "blanc", "P", "Option 5DL ; bicolores 934 toit noir (9LR), 932 toit noir mat (9TU)."),
        ("601", "Nero Cinema", "noir", "P", "Option 5CG ; bicolores 909 toit blanc (5EZ), 939 toit noir mat (9TV)."),
        ("111", "Rosso Passione", "rouge", "P", "Option 5CB ; bicolores 239 toit blanc (6Y0), 946 toit noir (6Y2), 971 toit noir mat (6WS)."),
        ("830", "Giallo Sorento", "jaune", "P", "Option 5CJ ; bicolores 827 toit blanc (9LP), 828 toit noir (9LS), 970 toit noir mat (9U1)."),
        ("678", "Arancio Sicilia", "orange", "P", "Code d'option illisible ; bicolores 681 toit blanc (5FA), 692 toit noir (9K1), 972 toit noir mat (9U3)."),
        ("609", "Grigio Moda", "gris", "M", "Option 8CZ ; bicolores 923 toit blanc (6Y1), 428 toit noir (9WP), 968 toit noir mat (9TZ)."),
        ("530", "Blu Venezia", "bleu_fonce", "M", "Option 5CC ; pas en Wagon ; bicolores 729 toit blanc (5ZX), 538 toit noir (7NM)."),
        ("612", "Grigio Maestro", "gris_anthracite", "M", "Option 5CD ; bicolores 957 toit noir (6Y3), 967 toit noir mat (9TY)."),
        ("390", "Verde Toscana", "vert", "M", "Option 5CE ; bicolores 930 toit blanc (5ZW), 434 toit noir (9WN), 969 toit noir mat (9U0)."),
        ("639", "Bronzo Donatello", "bronze", "M", "Code d'option illisible ; bicolores 975 toit noir (9WQ), 719 toit noir mat (9K2)."),
    ]),
    "124_spider": ([Cible("124 Spider", "348", "1")], NL.format("36?v=1779806812"),
                   "Prijslijst Fiat 124 Spider per 1 januari 2018 (Fiat Nederland) ; code peinture entre parenthèses, code d'option en remarque", 2018, [
        ("162", "Rosso Passione", "rouge", "P", "Option 5CA ; teinte sans supplément."), ("163", "Bianco Gelato", "blanc", "P", "Option 5CB."),
        ("201", "Bronzo Magnetico", "bronze", "M", "Option 210."), ("816", "Azzurro Italia", "bleu", "M", "Option 5DQ ; imprimé « Azzuro »."),
        ("807", "Grigio Argento", "argent", "M", "Option 5DP."), ("243", "Grigio Moda", "gris", "M", "Option 5CE."),
        ("244", "Nero Vesuvio", "noir", "M", "Option 5DN."), ("819", "Bianco Ghiaccio", "blanc_nacre", "S", "Option 4H5 ; « speciale lak »."),
    ]),
    "qubo_225": ([Cible("Qubo", "225", "1")], "https://www.media.stellantis.com/uploads/it/2016/FIAT/Listini/160614_Fiat_Qubo_Listino.pdf",
                 "Listino Fiat Qubo del 14 giugno 2016 (Fiat Italia) ; codes d'option seulement, teintes métallisées non nommées (option 210)", 2016, [
        ("", "Arancio Sicilia", "orange", "P", "Option 5JQ ; teinte sans supplément."), ("", "Rosso Passione", "rouge", "P", "Option 4H5."),
        ("", "Blu Riviera", "bleu", "P", "Option 6FW ; pas en Trekking 1.3 Multijet."), ("", "Bianco Gelato", "blanc", "P", "Option 4SA."),
    ]),
})
VERIF.update({("500l_330_2", c): _NL_EXTR for c in ("652", "268", "601", "111", "830", "678", "609", "530", "612", "390", "639")})
VERIF.update({("124_spider", c): _NL_EXTR for c in ("162", "163", "201", "816", "807", "243", "244", "819")})

LISTES["punto_199_3"] = ([Cible("Punto", "199", "3")], NL.format("30?v=1779806616"),
                         "Prijslijst Fiat Punto per 1 januari 2018 (Fiat Nederland) ; code peinture à trois chiffres, code d'option en remarque", 2018, [
    ("475", "Rock 'n Roll Blue", "bleu", "P", "Option 5CB ; teinte sans supplément."), ("296", "Glory White", "blanc", "P", "Option 5CA."),
    ("176", "Exotica Red", "rouge", "P", "Option 5CJ."), ("731", "Jeans Blu", "bleu", "M", "Option 5DR."),
    ("348", "Tech House Grey", "gris", "M", "Option 5DN."), ("876", "Crossover Black", "noir", "M", "Option 5CE."),
    ("679", "Underground Grey", "gris_anthracite", "M", "Option 5DT."),
])
VERIF.update({("punto_199_3", c): _NL_EXTR for c in ("475", "296", "176", "731", "348", "876", "679")})

COULEURS = [
    Couleur("Fiat", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
