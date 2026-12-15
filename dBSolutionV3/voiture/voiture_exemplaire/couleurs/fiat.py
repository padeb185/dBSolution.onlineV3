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
FIN = {"P": "unie", "M": "metallisee", "?": "non_precisee"}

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

COULEURS = [
    Couleur("Fiat", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
