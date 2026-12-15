# -*- coding: utf-8 -*-
"""
Audi — listes de prix officielles d'Audi Suisse (importateur AMAG, audi.ch / emea-dam.audi.com / media.audi.com),
section « Verniciature » / « Peintures » / « Lackierungen » : code de commande (deux caractères doublés, ex. « 2Y2Y »,
ou deux caractères seuls dans les listes 2024) et nom officiel. Relues en décembre 2026.
Le code de commande reprend le code couleur Audi (deux premiers caractères), sans toit contrasté ; il ne remplace pas le
code de retouche de l'étiquette (ex. « LY9C »).
Rapprochement avec le référentiel (d'après l'année modèle de la liste) :
  • Q3 / Q3 Sportback MJ26 (28.08.2025) → Q3 F3-III ;
  • A3 / S3 Sportback, Berline, allstreet MJ26 (23.07.2025) → A3 8Y phase 2 (restrictions S line / S3 en remarque) ;
  • A5 / S5 Avant et Berline MJ26 (01.01.2026) → A5 B10 ;
  • A6 Limousine / Avant MJ26 (01.01.2026) → A6 C9 (bicolores à toit Brillantschwarz « …A2 » en remarque) ;
  • A6 / S6 Avant, allroad MJ24 (01.01.2024) → A6 C8 ; Q5 / SQ5 MJ24 (01.01.2024) → Q5 FY phase 2 (disponibilité par
    version illisible dans le PDF : non reprise) ;
  • RS 3 Sportback / Berline MJ26 (01.01.2026) → RS3 8Y (marque « Audi RS »).
Non repris : A1 MJ26 (texte du PDF où codes et noms ne concordent pas), teintes individuelles Audi exclusive (Q0Q0) et
finitions mates exclusive (O0O0), qui ne sont pas des teintes fixes.
Finition : metallizzato / métallisé / Metallic → métallisée ; effetto perla(to) / effet nacré / Perleffekt → nacrée ;
tinta unita / uni / Uni → unie. Teinte : classement CarsCosts d'après le nom.
"""
from . import Cible, Couleur

SRC = {
    "q3": "https://media.audi.com/is/content/audi/country/ch/assets/preislisten/mj26/"
          "Audi_Q3_Preisliste_MJ26_ab_28.08.25_IT.pdf",
    "a3": "https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:975962a2-bc55-4cb7-a13d-5117f0e72a97/original/as/"
          "Audi_A3_S3_PA_Preisliste_MJ26_ab_23.07.25_FR.pdf",
    "a5": "https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:75b33a80-4da2-4d35-8471-8a238b6a6aa0/original/as/"
          "Audi_A5_Preisliste_MJ26_ab_01.01.26_IT.pdf",
    "a6c9": "https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:501db878-31c7-4cff-b184-ea1eb8960dc4/original/as/"
            "Audi_A6_Limousine_Avant_Preisliste_DE.pdf",
    "a6c8": "https://www.audi.ch/dam/nemo/ch/preislisten/mj24/Audi_A6_Preisliste_MJ24_ab_01.01.24_IT.pdf",
    "q5": "https://www.audi.ch/dam/nemo/ch/preislisten/mj24/Audi_Q5_SQ5_Preisliste_MJ24_ab_01.01.24_IT.pdf",
    "rs3": "https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:4a318669-483e-44ec-9c20-3e9627b5fb39/original/as/"
           "Audi_RS_3_Preisliste_MJ26_ab_01.01.26_IT.pdf",
}

# clé : (marque, cibles, libellé de la liste, année de validité, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "q3": ("Audi", [Cible("Q3", "F3-III")], "Listino prezzi Audi Q3 / Q3 Sportback MJ26, valevole dal 28.08.2025", 2025, [
        ("Z9Z9", "Bianco Arkona", "blanc", "unie", ""),
        ("2Y2Y", "Bianco Ghiaccio metallizzato", "blanc", "metallisee", ""),
        ("0E0E", "Nero Mythos metallizzato", "noir", "metallisee", ""),
        ("2D2D", "Blu Navarra metallizzato", "bleu_fonce", "metallisee", ""),
        ("B1B1", "Rosso Progressivo metallizzato", "rouge", "metallisee", ""),
        ("U8U8", "Blu Malpelo metallizzato", "bleu_fonce", "metallisee", ""),
        ("N7N7", "Grigio Tambora metallizzato", "gris", "metallisee", "Non disponible avec la ligne S line."),
        ("V6V6", "Verde Salvia metallizzato", "vert", "metallisee", ""),
        ("6Y6Y", "Grigio Daytona effetto perlato", "gris_anthracite", "nacree", "Uniquement avec la ligne S line."),
        ("1X1X", "Grigio Freccia effetto perlato", "gris", "nacree", ""),
    ]),
    "a3": ("Audi", [Cible("A3", "8Y", "2")], "Liste de prix Audi A3 / S3 MJ26, valable à partir du 23.07.2025", 2025, [
        ("Z9Z9", "Blanc Arkona", "blanc", "unie", ""),
        ("A2A2", "Noir brillant", "noir", "unie", "Uniquement S line et S3."),
        ("M4M4", "Vert District métallisé", "vert", "metallisee", ""),
        ("2Y2Y", "Blanc Glacier métallisé", "blanc", "metallisee", ""),
        ("H1H1", "Gris Manhattan métallisé", "gris_anthracite", "metallisee", "Non disponible en S line ni sur S3."),
        ("0E0E", "Noir Mythe métallisé", "noir", "metallisee", ""),
        ("2D2D", "Bleu Navarra métallisé", "bleu_fonce", "metallisee", ""),
        ("9W9W", "Bleu Ascari métallisé", "bleu", "metallisee", "Uniquement S line et S3."),
        ("B1B1", "Rouge Progressif métallisé", "rouge", "metallisee", ""),
        ("R1R1", "Jaune Python métallisé", "jaune", "metallisee", "Uniquement S line, allstreet et S3."),
        ("1X1X", "Gris Flèche effet nacré", "gris", "nacree", "Non disponible en S line ni sur S3."),
        ("6Y6Y", "Gris Daytona effet nacré", "gris_anthracite", "nacree", "Uniquement S line et S3."),
    ]),
    "a5": ("Audi", [Cible("A5", "B10")], "Listino prezzi Audi A5 / S5 MJ26, valevole dal 01.01.2026", 2026, [
        ("Z9Z9", "Bianco Arkona", "blanc", "unie", ""),
        ("G5G5", "Grigio Magnete", "gris", "unie", "Uniquement avec Edition One."),
        ("9W9W", "Blu Ascari metallizzato", "bleu", "metallisee", "Uniquement avec la ligne S line."),
        ("Z7Z7", "Grigio Chronos metallizzato", "gris", "metallisee", "Non disponible avec le pack S line sport."),
        ("5U5U", "Blu Firmamento metallizzato", "bleu_fonce", "metallisee", ""),
        ("L5L5", "Argento Floret metallizzato", "argent", "metallisee", "Non disponible avec l'extérieur S line."),
        ("2Y2Y", "Bianco Ghiaccio metallizzato", "blanc", "metallisee", ""),
        ("S5S5", "Rosso Grenadine metallizzato", "rouge_fonce", "metallisee", ""),
        ("H3H3", "Blu Orizzonte metallizzato", "bleu_clair", "metallisee", ""),
        ("0E0E", "Nero Mythos metallizzato", "noir", "metallisee", ""),
        ("6Y6Y", "Grigio Daytona effetto perlato", "gris_anthracite", "nacree", "Uniquement avec la ligne S line."),
    ]),
    "a6c9": ("Audi", [Cible("A6", "C9")], "Preisliste Audi A6 Limousine / Avant MJ26, gültig ab 01.01.2026", 2026, [
        ("Z9Z9", "Arkonaweiss", "blanc", "unie", "Limousine : aussi avec toit Brillantschwarz (Z9A2)."),
        ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", "Limousine : aussi avec toit Brillantschwarz (9WA2)."),
        ("Z7Z7", "Chronosgrau Metallic", "gris", "metallisee", "Limousine : aussi avec toit Brillantschwarz (Z7A2)."),
        ("5U5U", "Firmamentblau Metallic", "bleu_fonce", "metallisee", "Limousine : aussi avec toit Brillantschwarz (5UA2)."),
        ("L5L5", "Florettsilber Metallic", "argent", "metallisee", "Limousine : aussi avec toit Brillantschwarz (L5A2)."),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", "Limousine : aussi avec toit Brillantschwarz (2YA2)."),
        ("S5S5", "Grenadinerot Metallic", "rouge_fonce", "metallisee", "Limousine : aussi avec toit Brillantschwarz (S5A2)."),
        ("9E9E", "Madeirabraun Metallic", "marron", "metallisee", "Limousine : aussi avec toit Brillantschwarz (9EA2)."),
        ("S8S8", "Mitternachtsgrün Metallic", "vert_bouteille", "metallisee",
         "Limousine : aussi avec toit Brillantschwarz (S8A2)."),
        ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris_anthracite", "nacree", ""),
    ]),
    "a6c8": ("Audi", [Cible("A6", "C8")], "Listino prezzi Audi A6 / S6 Avant, A6 allroad MJ24, valevole dal 01.01.2024",
             2024, [
        ("A2", "Nero brillante", "noir", "unie", ""), ("Z9", "Bianco Arkona", "blanc", "unie", ""),
        ("Z7", "Grigio Chronos metallizzato", "gris", "metallisee", ""),
        ("5U", "Blu Firmamento metallizzato", "bleu_fonce", "metallisee", ""),
        ("L5", "Argento Floret metallizzato", "argent", "metallisee", ""),
        ("2Y", "Bianco Ghiaccio metallizzato", "blanc", "metallisee", ""),
        ("H1", "Grigio Manhattan metallizzato", "gris_anthracite", "metallisee", ""),
        ("0E", "Nero Mythos metallizzato", "noir", "metallisee", ""),
        ("S5", "Rosso Granatina metallizzato", "rouge_fonce", "metallisee", ""),
        ("9E", "Marrone Madeira metallizzato", "marron", "metallisee", ""),
        ("9W", "Blu Ascari metallizzato", "bleu", "metallisee", ""),
        ("6Y", "Grigio Daytona effetto perla", "gris_anthracite", "nacree", ""),
    ]),
    "q5": ("Audi", [Cible("Q5", "FY", "2")], "Listino prezzi Audi Q5 / SQ5 / Q5 TFSI e MJ24, valevole dal 01.01.2024",
           2024, [
        ("A2", "Nero Brillante", "noir", "unie", ""), ("Z9", "Bianco Arkona", "blanc", "unie", ""),
        ("L5", "Argento Floret metallizzato", "argent", "metallisee", ""),
        ("2Y", "Bianco Ghiaccio metallizzato", "blanc", "metallisee", ""),
        ("H1", "Grigio Manhattan metallizzato", "gris_anthracite", "metallisee", ""),
        ("0E", "Nero Mythos metallizzato", "noir", "metallisee", ""),
        ("2D", "Blu Navarra metallizzato", "bleu_fonce", "metallisee", ""),
        ("6I", "Ultra Blue metallizzato", "bleu", "metallisee", ""),
        ("M4", "Verde District metallizzato", "vert", "metallisee", ""),
        ("Z7", "Grigio Chronos metallizzato", "gris", "metallisee", ""),
        ("6Y", "Grigio Daytona effetto perla", "gris_anthracite", "nacree", ""),
    ]),
    "rs3": ("Audi RS", [Cible("RS3", "8Y")], "Listino prezzi Audi RS 3 MJ26, valevole dal 01.01.2026", 2026, [
        ("Z9Z9", "Bianco Arkona", "blanc", "unie", ""),
        ("7R7R", "Verde Kyalami", "vert", "unie", ""),
        ("9W9W", "Blu Ascari metallizzato", "bleu", "metallisee", ""),
        ("8R8R", "Grigio Kemora metallizzato", "gris", "metallisee", ""),
        ("0E0E", "Nero Mythos metallizzato", "noir", "metallisee", ""),
        ("B1B1", "Rosso Progressivo metallizzato", "rouge", "metallisee", ""),
        ("R1R1", "Giallo Pitone metallizzato", "jaune", "metallisee", ""),
        ("6Y6Y", "Grigio Daytona effetto perlato", "gris_anthracite", "nacree", ""),
    ]),
}

# --- Lot 2 (décembre 2026) : listes de prix Audi Suisse MJ26 (emea-dam.audi.com), en allemand -----------------
_EMEA = "https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:{}/original/as/{}"
SRC.update({
    "q8": _EMEA.format("8a37f5ae-664c-41cd-92a4-8a8a7f8ace5d", "Audi_Q8_Preisliste_MJ26_mit_PlugIn_ab_01.01.26_DE.pdf"),
    "a6etron": _EMEA.format("cc182a26-a1cf-4198-a2ab-2eab8229dcdd", "Audi_A6_e-tron_Preisliste_MJ26_ab_01.01.2026_DE.pdf"),
    "q4": _EMEA.format("77547dc8-e3d7-4a3d-a086-d6ecfd911439", "Audi_Q4_e-tron_inkl_Sportback_Preisliste_MJ26_01.01.26_DE.pdf"),
    "a8": _EMEA.format("ee297bc2-4c38-42a8-84c4-87b9dd1527dd", "Audi_A8_Preisliste_MJ26_ab_01.01.26_DE.pdf"),
})
_Q8 = [
    ("0Q0Q", "Carraraweiss", "blanc", "unie", "De série."),
    ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""),
    ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
    ("W0W0", "Chilirot Metallic", "rouge", "metallisee", ""),
    ("F0F0", "Satellitsilber Metallic", "argent", "metallisee", ""),
    ("D6D6", "Waitomoblau Metallic", "bleu", "metallisee", ""),
    ("2Z2Z", "Sakhirgold Metallic", "or", "metallisee", "Offre Audi Sport GmbH."),
    ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", "Offre Audi Sport GmbH."),
    ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", ""),
]
_A6E = [
    ("G5G5", "Magnetgrau", "gris", "unie", "De série."),
    ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""),
    ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
    ("U8U8", "Malpeloblau Metallic", "bleu", "metallisee", ""),
    ("3D3D", "Plasmablau Metallic", "bleu", "metallisee", ""),
    ("7M7M", "Siambeige Metallic", "beige", "metallisee", ""),
    ("2L2L", "Taifungrau Metallic", "gris", "metallisee", ""),
    ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", ""),
]
_A8 = [
    ("A2A2", "Brillantschwarz", "noir", "unie", "De série."),
    ("9E9E", "Madeirabraun Metallic", "marron", "metallisee", ""),
    ("5U5U", "Firmamentblau Metallic", "bleu_fonce", "metallisee", ""),
    ("L5L5", "Florettsilber Metallic", "argent", "metallisee", ""),
    ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""),
    ("H1H1", "Manhattangrau Metallic", "gris_anthracite", "metallisee", "Pas sur la S8 ; pas avec l'extérieur S line."),
    ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
    ("6I6I", "Ultrablau Metallic", "bleu", "metallisee", "Seulement avec l'extérieur S line."),
    ("Z7Z7", "Chronosgrau Metallic", "gris", "metallisee", "Pas sur la S8."),
    ("R5R5", "Sebringschwarz Kristalleffekt", "noir", "speciale", ""),
    ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", "Seulement avec l'extérieur S line."),
]
LISTES.update({
    "q8": ("Audi", [Cible("Q8", "4M", "2")], "Preisliste Audi Q8 / Q8 TFSI e / SQ8 MJ26, gültig ab 01.01.2026", 2026, _Q8),
    "a6etron": ("Audi", [Cible("A6 e-tron", "PPE")], "Preisliste Audi A6 / S6 e-tron MJ26, gültig ab 01.01.2026", 2026, _A6E),
    "q4": ("Audi", [Cible("Q4 e-tron", "FZ", "1")], "Preisliste Audi Q4 e-tron / Q4 Sportback e-tron MJ26, gültig ab 01.01.2026", 2026, [
        ("C2C2", "Kieselgrau", "gris", "unie", ""),
        ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
        ("2D2D", "Navarrablau Metallic", "bleu", "metallisee", ""),
        ("2L2L", "Taifungrau Metallic", "gris", "metallisee", ""),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""),
        ("5Y5Y", "Geysirblau Metallic", "bleu_clair", "metallisee", ""),
        ("L5L5", "Florettsilber Metallic", "argent", "metallisee", ""),
        ("J6J6", "Auroraviolett Metallic", "violet", "metallisee", ""),
    ]),
    "a8": ("Audi", [Cible("A8", "D5")], "Preisliste Audi A8 / A8 L / S8 MJ26, gültig ab 01.01.2026", 2026, _A8),
})
# mêmes listes pour les modèles S (marque « Audi S » dans le référentiel)
for _cle, _cib in (("q8", "SQ8|4M"), ("a6etron", "S6 e-tron|PPE"), ("a8", "S8|D5")):
    _m, _g = _cib.split("|")
    SRC[_cle + "_s"] = SRC[_cle]
    _l = LISTES[_cle]
    LISTES[_cle + "_s"] = ("Audi S", [Cible(_m, _g)], _l[2], _l[3],
                           [r for r in _l[4] if not (_cle == "a8" and r[0] in ("H1H1", "Z7Z7"))])

# --- Lot 3 (décembre 2026) : Q2, Q7, Q5 (GU), e-tron GT, Q6 e-tron — listes Audi Suisse MJ26 / MJ27 en allemand ---
SRC.update({
    "q2": _EMEA.format("718a8405-0b19-47c6-9769-d8b492e671d2", "Audi_Q2_Preisliste_MJ26_ab_01.01.26_DE.pdf"),
    "q7": _EMEA.format("31361e6d-02a1-4bea-a8de-cfd190495d29", "Audi_Q7_Preisliste_MJ26_ab_27.05.25_DE.pdf"),
    "q5gu": _EMEA.format("215d39eb-b541-4734-bdef-5c5e23b1bd11", "Audi_Q5_SQ5_Preisliste_MJ26_ab_01.01.26_DE.pdf"),
    "etrongt": _EMEA.format("32009a89-845a-4c63-94c7-14ca6071a958", "Audi_e-tron_GT_Preisliste_MJ26_ab_01.01.26_DE.pdf"),
    "q6": _EMEA.format("51db1ac2-020d-4962-a385-d56d4e60ed06", "Audi_Q6_e-tron_Preisliste_DE.pdf"),
})
_SL = "Seulement avec l'extérieur S line."
LISTES.update({
    "q2": ("Audi", [Cible("Q2", "GA", "2")], "Preisliste Audi Q2 / SQ2 MJ26, gültig ab 01.01.2026", 2026, [
        ("A2A2", "Brillantschwarz", "noir", "unie", ""), ("Z9Z9", "Arkonaweiss", "blanc", "unie", ""),
        ("L5L5", "Florettsilber Metallic", "argent", "metallisee", ""), ("2D2D", "Navarrablau Metallic", "bleu", "metallisee", ""),
        ("H1H1", "Manhattangrau Metallic", "gris_anthracite", "metallisee", ""),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""), ("B1B1", "Progressivrot Metallic", "rouge", "metallisee", ""),
        ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", "Pas avec le pack extérieur SQ2 (YNY)."),
        ("N8N8", "Tausilber Metallic", "argent", "metallisee", "En advanced, S line et SQ2 : seulement avec boucliers contrastés."),
        ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", _SL + " Offre Audi Sport GmbH."),
        ("1X1X", "Pfeilgrau Perleffekt", "gris", "nacree", "En S line et SQ2 : seulement avec bouclier contrasté."),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", ""),
    ]),
    "q7": ("Audi", [Cible("Q7", "4M", "2")], "Preisliste Audi Q7 / Q7 TFSI e / SQ7 MJ26, gültig ab 27.05.2025", 2025, [
        ("0Q0Q", "Carraraweiss", "blanc", "unie", "De série."),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""), ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
        ("D6D6", "Waitomoblau Metallic", "bleu", "metallisee", ""), ("F0F0", "Satellitsilber Metallic", "argent", "metallisee", ""),
        ("5Q5Q", "Vikunjabeige Metallic", "beige", "metallisee", "Pas en S line ni SQ7."),
        ("3V3V", "Tamarindenbraun Metallic", "marron", "metallisee", "Pas en S line ni SQ7."),
        ("3M3M", "Samuraigrau Metallic", "gris", "metallisee", "Pas en S line ni SQ7."),
        ("W0W0", "Chilirot Metallic", "rouge", "metallisee", "S line et SQ7 seulement."),
        ("2Z2Z", "Sakhirgold Metallic", "or", "metallisee", "Offre Audi Sport GmbH."),
        ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", "S line et SQ7 seulement ; offre Audi Sport GmbH."),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", "S line et SQ7 seulement."),
    ]),
    "q5gu": ("Audi", [Cible("Q5", "GU")], "Preisliste Audi Q5 / SQ5 / Q5 e-hybrid (SUV et Sportback) MJ26, gültig ab 01.01.2026", 2026, [
        ("Z9Z9", "Arkonaweiss", "blanc", "unie", ""),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""), ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
        ("2D2D", "Navarrablau Metallic", "bleu", "metallisee", ""), ("N7N7", "Tamboragrau Metallic", "gris", "metallisee", ""),
        ("M4M4", "Distriktgrün Metallic", "vert", "metallisee", ""),
        ("6I6I", "Ultrablau Metallic", "bleu", "metallisee", _SL), ("2Z2Z", "Sakhirgold Metallic", "or", "metallisee", _SL),
        ("L5L5", "Florettsilber Metallic", "argent", "metallisee", "Pas avec l'extérieur S line."),
        ("S5S5", "Grenadinerot Metallic", "rouge", "metallisee", ""),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", _SL),
    ]),
    "etrongt": ("Audi", [Cible("e-tron GT", "J1", "2")], "Preisliste Audi e-tron GT / S e-tron GT / RS e-tron GT MJ26, gültig ab 01.01.2026", 2026, [
        ("Z9Z9", "Arkonaweiss", "blanc", "unie", ""),
        ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""), ("L5L5", "Florettsilber Metallic", "argent", "metallisee", ""),
        ("8R8R", "Kemoragrau Metallic", "gris", "metallisee", ""), ("B1B1", "Progressivrot Metallic", "rouge", "metallisee", ""),
        ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", ""),
        ("E8E8", "Bedfordgrün Metallic", "vert", "metallisee", "Pas sur toutes les versions (colonnes illisibles)."),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", ""),
        ("6Z6Z", "Nimbusgrau Perleffekt", "gris", "nacree", "Pas sur toutes les versions (colonnes illisibles)."),
    ]),
    "q6": ("Audi", [Cible("Q6 e-tron", "PPE")], "Preisliste Audi Q6 / SQ6 e-tron (SUV et Sportback) MJ27, gültig ab 08.06.2026", 2026, [
        ("G5G5", "Magnetgrau", "gris", "unie", "De série."),
        ("2Y2Y", "Gletscherweiss Metallic", "blanc", "metallisee", ""), ("H1H1", "Manhattangrau Metallic", "gris_anthracite", "metallisee", ""),
        ("0E0E", "Mythosschwarz Metallic", "noir", "metallisee", ""), ("3D3D", "Plasmablau Metallic", "bleu", "metallisee", ""),
        ("9W9W", "Ascariblau Metallic", "bleu", "metallisee", ""), ("G1G1", "Soneirarot Metallic", "rouge", "metallisee", ""),
        ("6Y6Y", "Daytonagrau Perleffekt", "gris", "nacree", ""),
    ]),
})
_EXCL = {"q7": {"5Q5Q", "3V3V", "3M3M"}, "q5gu": {"L5L5"}}
for _cle, _m, _mq, _g, _ph in (("q7", "SQ7", "Audi S", "4M", "2"), ("q5gu", "SQ5", "Audi S", "GU", None),
                               ("etrongt", "S e-tron GT", "Audi S", "J1", "2"), ("q6", "SQ6 e-tron", "Audi S", "PPE", None)):
    SRC[_cle + "_s"] = SRC[_cle]
    _l = LISTES[_cle]
    LISTES[_cle + "_s"] = (_mq, [Cible(_m, _g, _ph) if _ph else Cible(_m, _g)], _l[2], _l[3],
                           [r for r in _l[4] if r[0] not in _EXCL.get(_cle, set())])

# --- Lot 4 (décembre 2026) : copies de listes de prix Audi Deutschland publiées par l'Audi Zentrum Ingolstadt
# (audi-zentrum-ingolstadt.de/media/…). A7 4K : codes imprimés entre parenthèses. A1 GB, A4 B9 phase 2, Q2 GA
# phase 1 : la liste imprime les codes dans une colonne séparée, sans les relier aux noms → noms seuls (code vide).
_AZI = "https://www.audi-zentrum-ingolstadt.de/media/{}"
_CP = " (copie publiée par l'Audi Zentrum Ingolstadt)"
SRC.update({"a7": _AZI.format("preisliste_a7-sportback.pdf"), "a1gb": _AZI.format("preisliste_a1_2025.pdf"),
            "a4b9": _AZI.format("preisliste_a4-limousine_a4-avant_a4-allroad-quattro.pdf"),
            "q2ga1": _AZI.format("q2_2019-preisliste.pdf")})
_NC = "Code non relié au nom dans la liste."
LISTES.update({
    "a7": ("Audi", [Cible("A7", "4K")], "Preisliste Audi A7 Sportback (Audi Deutschland)" + _CP, 2018, [
        ("A2", "Brillantschwarz", "noir", "unie", ""), ("T9", "Ibisweiß", "blanc", "unie", ""),
        ("F4", "Vesuvgrau Metallic", "gris_anthracite", "metallisee", ""), ("L5", "Florettsilber Metallic", "argent", "metallisee", ""),
        ("2F", "Sohobraun Metallic", "marron", "metallisee", ""),
        ("2L", "Taifungrau Metallic", "gris", "metallisee", "Pas avec le pack extérieur S line."),
        ("2Y", "Gletscherweiß Metallic", "blanc", "metallisee", ""),
        ("Y1", "Tangorot Metallic", "rouge", "metallisee", "Seulement avec le pack extérieur S line."),
        ("5U", "Firmamentblau Metallic", "bleu_fonce", "metallisee", ""), ("N3", "Karatbeige Metallic", "beige", "metallisee", ""),
        ("6Y", "Daytonagrau Perleffekt", "gris", "nacree", "Seulement avec le pack extérieur S line."),
        ("7W", "Tritonblau Metallic", "bleu", "metallisee", "Pas avec le pack extérieur S line."),
        ("0E", "Mythosschwarz Metallic", "noir", "metallisee", ""),
    ]),
    "a1gb": ("Audi", [Cible("A1", "GB")], "Preisliste Audi A1 Sportback / A1 allstreet (Audi Deutschland)" + _CP, 2025, [
        ("", "Cortinaweiß", "blanc", "unie", _NC + " Pas avec le dôme de toit contrasté."),
        ("", "Gletscherweiß Metallic", "blanc", "metallisee", _NC), ("", "Tausilber Metallic", "argent", "metallisee", _NC),
        ("", "Distriktgrün Metallic", "vert", "metallisee", _NC), ("", "Pfeilgrau Perleffekt", "gris", "nacree", _NC),
        ("", "Mythosschwarz Metallic", "noir", "metallisee", _NC), ("", "Progressivrot Metallic", "rouge", "metallisee", _NC),
        ("", "Navarrablau Metallic", "bleu", "metallisee", _NC),
        ("", "Chronosgrau Metallic", "gris", "metallisee", _NC + " Seulement en S line."),
    ]),
    "a4b9": ("Audi", [Cible("A4", "B9", "2")], "Preisliste Audi A4 Limousine / Avant / allroad quattro (Audi Deutschland)" + _CP, 2024, [
        ("", "Arkonaweiß", "blanc", "unie", _NC), ("", "Brillantschwarz", "noir", "unie", _NC + " Pas en S line."),
        ("", "Navarrablau Metallic", "bleu", "metallisee", _NC), ("", "Gletscherweiß Metallic", "blanc", "metallisee", _NC),
        ("", "Mythosschwarz Metallic", "noir", "metallisee", _NC), ("", "Distriktgrün Metallic", "vert", "metallisee", _NC),
        ("", "Progressivrot Metallic", "rouge", "metallisee", _NC + " Pas sur l'allroad quattro."),
        ("", "Florettsilber Metallic", "argent", "metallisee", _NC + " Pas en S line."),
        ("", "Manhattangrau Metallic", "gris_anthracite", "metallisee", _NC + " Pas en S line."),
        ("", "Chronosgrau Metallic", "gris", "metallisee", _NC + " S line et allroad quattro seulement."),
        ("", "Ascariblau Metallic", "bleu", "metallisee", _NC + " S line seulement."),
        ("", "Daytonagrau Perleffekt", "gris", "nacree", _NC + " S line seulement."),
    ]),
    "q2ga1": ("Audi", [Cible("Q2", "GA", "1")], "Preisliste Audi Q2 Modelljahr 2019 (Audi Deutschland)" + _CP, 2018, [
        ("", "Brillantschwarz", "noir", "unie", "Code non imprimé. Pas avec le pack extérieur S line."),
        ("", "Ibisweiß", "blanc", "unie", "Code non imprimé."), ("", "Vegasgelb", "jaune", "unie", "Code non imprimé."),
        ("", "Quantumgrau", "gris", "unie", "Code non imprimé."), ("", "Korallenorange Metallic", "orange", "metallisee", "Code non imprimé."),
        ("", "Nanograu Metallic", "gris", "metallisee", "Code non imprimé."), ("", "Florettsilber Metallic", "argent", "metallisee", "Code non imprimé."),
        ("", "Gletscherweiß Metallic", "blanc", "metallisee", "Code non imprimé."), ("", "Mythosschwarz Metallic", "noir", "metallisee", "Code non imprimé."),
        ("", "Tangorot Metallic", "rouge", "metallisee", "Code non imprimé."), ("", "Arablau Kristalleffekt", "bleu", "speciale", "Code non imprimé."),
        ("", "Daytonagrau Perleffekt", "gris", "nacree", "Code non imprimé. Seulement avec le pack sport S line."),
    ]),
})
SRC["a7_s"] = SRC["a7"]
LISTES["a7_s"] = ("Audi S", [Cible("S7", "4K")], LISTES["a7"][2], 2018, [r for r in LISTES["a7"][4] if r[0] not in ("2L", "7W")])

COULEURS = [
    Couleur(marque, code, nom, teinte, fin, cibles, SRC[cle], annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Audi Suisse).", rem) if x))
    for cle, (marque, cibles, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, fin, rem in lignes
]

# --- Guides de prix et d'équipement Audi UK (« Pricing and Specification Guide »), copies publiées par xr793.com ---
# Code imprimé : code couleur Audi à deux caractères. Teintes « Audi exclusive » non reprises (au choix, sans liste fixe).
XR_A = "https://xr793.com/wp-content/uploads/2022/10/{}"
_XRA = " (Audi UK ; copie publiée par xr793.com)"
_STD = "Teinte de série ; type non imprimé."
LISTES_UK = {
    "a4_b8_1": ("Audi", [Cible("A4", "B8", "1")], "2008-Audi-A4-UK.pdf", "Pricing and Specification Guide A4 Saloon/Avant, édition 4, juillet 2008 (MY2009)", 2008, [
        ("A2", "Brilliant black", "noir", "?", _STD), ("C8", "Brilliant red", "rouge", "?", _STD), ("T9", "Ibis white", "blanc", "?", _STD),
        ("Q9", "Aruba blue", "bleu", "N", ""), ("Q1", "Liquid blue", "bleu", "M", ""), ("X5", "Meteor grey", "gris_anthracite", "N", ""),
        ("1R", "Lava grey", "gris_anthracite", "N", ""), ("L8", "Phantom black", "noir", "N", ""), ("P5", "Ice silver", "argent", "M", ""),
        ("9C", "Garnet red", "rouge_fonce", "M", ""), ("9X", "Dakar beige", "beige", "M", ""),
        ("9F", "Sphere blue", "bleu", "M", "S line seulement."), ("Q4", "Quartz grey", "gris", "M", "S line seulement."),
        ("3W", "Deep green", "vert_bouteille", "N", "S line seulement."), ("8A", "Deep sea blue", "bleu_fonce", "N", "S line seulement."),
        ("N9", "Misano red", "rouge", "N", "S line seulement."), ("U7", "Monza silver", "argent", "M", "S line seulement."),
    ]),
    "a4_b8_2": ("Audi", [Cible("A4", "B8", "2")], "2012-Audi-A4-A4-Allroad-S4-UK.pdf", "Pricing and Specification Guide A4, A4 allroad et S4, août 2012", 2012, [
        ("T9", "Ibis white", "blanc", "U", ""), ("2Y", "Glacier white", "blanc", "M", ""), ("S9", "Scuba blue", "bleu", "M", "Pas sur S4."),
        ("P5", "Ice silver", "argent", "M", ""), ("1R", "Lava grey", "gris_anthracite", "N", ""), ("Y7", "Dakota grey", "gris", "M", ""),
        ("0C", "Monsoon grey", "gris", "M", ""), ("L8", "Phantom black", "noir", "N", ""), ("1G", "Volcano red", "rouge_fonce", "M", ""),
        ("W1", "Moonlight blue", "bleu_fonce", "M", ""), ("4U", "Teak brown", "marron", "M", "Pas sur S4."),
        ("A2", "Brilliant black", "noir", "U", ""), ("C8", "Brilliant red", "rouge", "?", "Pas sur A4 allroad ni S4 ; type non imprimé."),
        ("0D", "Cuvée silver", "argent", "M", "Pas sur S4."), ("N9", "Misano red", "rouge", "N", "S line, Black Edition et S4."),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "S line et Black Edition ; pas sur S4."),
    ]),
    "s4_b8": ("Audi S", [Cible("S4", "B8", "1")], "2012-Audi-A4-A4-Allroad-S4-UK.pdf", "Pricing and Specification Guide A4, A4 allroad et S4, août 2012", 2012, [
        ("K0", "Estoril blue", "bleu", "S", "« Crystal effect » ; S4 seulement."),
    ]),
    "a4_b9_1": ("Audi", [Cible("A4", "B9", "1")], "2016-Audi-A4-UK.pdf", "Guide « The all-new Audi A4 », non daté (fin 2015 d'après le texte)", 2015, [
        ("T9", "Ibis white", "blanc", "U", ""), ("W3", "Argus brown", "marron", "M", ""), ("A2", "Brilliant black", "noir", "U", ""),
        ("Q6", "Gotland green", "vert", "M", ""), ("2Y", "Glacier white", "blanc", "M", ""), ("Y1", "Tango red", "rouge", "M", ""),
        ("0D", "Cuvée silver", "argent", "M", ""), ("T7", "Matador red", "rouge_fonce", "M", ""), ("L5", "Floret silver", "argent", "M", ""),
        ("S9", "Scuba blue", "bleu", "M", ""), ("H1", "Manhattan grey", "gris_anthracite", "M", ""), ("W1", "Moonlight blue", "bleu_fonce", "M", ""),
        ("0C", "Monsoon grey", "gris", "M", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", "S line seulement."), ("0E", "Mythos black", "noir", "M", ""),
    ]),
    "a3_8p_1": ("Audi", [Cible("A3", "8P", "1")], "2006-Audi-A3-UK.pdf", "Pricing and Specification Guide A3 / A3 Sportback, édition 1, avril 2006 (MY2007)", 2006, [
        ("A2", "Brilliant black", "noir", "?", _STD), ("C8", "Brilliant red", "rouge", "?", _STD),
        ("9X", "Dakar beige", "beige", "?", _STD + " A3 Sportback seulement."), ("9N", "Toucan yellow", "jaune", "?", _STD),
        ("C2", "Avus silver", "argent", "N", "S line seulement."), ("2S", "Akoya silver", "argent", "M", ""),
        ("3W", "Deep green", "vert_bouteille", "N", ""), ("F5", "Dolphin grey", "gris", "M", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""),
        ("1R", "Lava grey", "gris_anthracite", "N", ""), ("Q1", "Liquid blue", "bleu", "M", ""), ("5B", "Silver", "argent", "M", ""),
        ("2Y", "Mauritius blue", "bleu", "N", ""), ("P7", "Moro blue", "bleu_fonce", "N", ""), ("L8", "Phantom black", "noir", "N", ""),
        ("N9", "Misano red", "rouge", "N", "S line seulement."),
    ]),
    "a3_8v_1": ("Audi", [Cible("A3", "8V", "1")], "2013-Audi-A3-S3-UK.pdf", "Pricing and Specification Guide A3 et nouvelle S3, août 2013", 2013, [
        ("A2", "Brilliant black", "noir", "?", _STD), ("Y5", "Amalfi white", "blanc", "?", _STD), ("C8", "Brilliant red", "rouge", "?", _STD),
        ("L8", "Phantom black", "noir", "N", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("2Y", "Glacier white", "blanc", "M", ""),
        ("S9", "Scuba blue", "bleu", "M", ""), ("M5", "Beluga brown", "marron", "M", ""), ("3A", "Shiraz red", "rouge_fonce", "M", ""),
        ("Y7", "Dakota grey", "gris", "M", ""), ("P5", "Ice silver", "argent", "M", ""), ("0C", "Monsoon grey", "gris", "M", ""),
        ("N9", "Misano red", "rouge", "N", "Optionnelle et S line."),
    ]),
    "s3_8v": ("Audi S", [Cible("S3", "8V", "1")], "2013-Audi-A3-S3-UK.pdf", "Pricing and Specification Guide A3 et nouvelle S3, août 2013", 2013, [
        ("A2", "Brilliant black", "noir", "?", _STD), ("Y5", "Amalfi white", "blanc", "?", _STD), ("C8", "Brilliant red", "rouge", "?", _STD),
        ("L8", "Phantom black", "noir", "N", ""), ("2Y", "Glacier white", "blanc", "M", ""), ("M5", "Beluga brown", "marron", "M", ""),
        ("P5", "Ice silver", "argent", "M", ""), ("0C", "Monsoon grey", "gris", "M", ""), ("N9", "Misano red", "rouge", "N", ""),
        ("K0", "Estoril blue", "bleu", "S", "« Crystal effect » ; S3 seulement."), ("H8", "Panther black", "noir", "S", "« Crystal effect » ; S3 seulement."),
    ]),
}
_FA = {"U": "unie", "M": "metallisee", "N": "nacree", "S": "speciale", "?": "non_precisee"}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK.items() for code, nom, teinte, f, rem in lignes
]

_SL = "S line seulement."
LISTES_UK2 = {
    "q7_4l_1": ("Audi", [Cible("Q7", "4L", "1")], "2007-Audi-Q7-UK.pdf", "Pricing and Specification Guide Q7, édition 5, février 2007", 2007, [
        ("A1", "Night black", "noir", "?", "Teinte de série ; type non imprimé."), ("6L", "Bahia beige", "beige", "M", ""), ("5Q", "Condor grey", "gris", "M", ""),
        ("8M", "Sycamore green", "vert", "M", ""), ("5B", "Silver", "argent", "M", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""),
        ("5F", "Cobalt blue", "bleu", "M", ""), ("Q4", "Quartz grey", "gris", "M", ""), ("1R", "Lava grey", "gris_anthracite", "N", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", _SL), ("5W", "Mugello blue", "bleu", "N", _SL),
    ]),
    "q5_8r_1": ("Audi", [Cible("Q5", "8R", "1")], "2008-Audi-Q5-UK.pdf", "Pricing and Specification Guide Q5, édition 1, septembre 2008 (MY2009)", 2008, [
        ("A2", "Brilliant black", "noir", "U", ""), ("T9", "Ibis white", "blanc", "U", ""), ("P5", "Ice silver", "argent", "M", ""),
        ("9X", "Dakar beige", "beige", "M", ""), ("1J", "Tungsten grey", "gris", "M", ""), ("U7", "Monza silver", "argent", "M", _SL),
        ("X5", "Meteor grey", "gris_anthracite", "N", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""), ("1R", "Lava grey", "gris_anthracite", "N", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("Q4", "Quartz grey", "gris", "N", "Imprimée sous « pearl effect » (métallisée dans d'autres guides)."),
        ("6Y", "Daytona grey", "gris_anthracite", "N", _SL), ("X4", "Stratos blue", "bleu", "N", "Disponibilité imprimée ambiguë."),
        ("8A", "Deep sea blue", "bleu_fonce", "N", "Disponibilité imprimée ambiguë."),
    ]),
    "a6_c7_1": ("Audi", [Cible("A6", "C7", "1")], "2011-Audi-A6-Jan-11-UK.pdf", "Pricing and Specification Guide nouvelle A6 Saloon, édition 1.0, janvier 2011", 2011, [
        ("A2", "Brilliant black", "noir", "?", "Teinte de série ou S line ; type non imprimé."), ("T9", "Ibis white", "blanc", "?", "Teinte de série ou S line ; type non imprimé."),
        ("Y7", "Dakota grey", "gris", "M", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("Q4", "Quartz grey", "gris", "M", ""),
        ("W1", "Moonlight blue", "bleu_fonce", "M", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""), ("P5", "Ice silver", "argent", "M", ""),
        ("4N", "Oolong grey", "gris", "M", ""), ("4J", "Havanna black", "noir", "M", ""), ("L8", "Phantom black", "noir", "N", ""),
        ("U0", "Aviator blue", "bleu", "M", ""),
    ]),
    "a6_c6_1": ("Audi", [Cible("A6", "C6", "1")], "2006-Audi-A6-Price-List-UK.pdf", "Liste de prix A6 Saloon/Avant, février 2006 (MY2006)", 2006, [
        ("Y9B", "Brilliant Black", "noir", "?", "Teinte de série ; type non imprimé."), ("Y5K", "Brilliant Blue", "bleu", "?", "Teinte de série ; type non imprimé."),
        ("Y5R", "Aero Blue", "bleu", "M", ""), ("Y7H", "Akoya Silver", "argent", "M", ""), ("Y7Q", "Atlas Grey", "gris", "M", ""),
        ("Y1Q", "Dakar Beige", "beige", "M", ""), ("Z7Q", "Oyster Grey", "gris_clair", "M", ""), ("Y7W", "Silver", "argent", "M", ""),
        ("Z7R", "Aurora Blue", "bleu", "N", ""), ("Z3G", "Canyon Red", "rouge_fonce", "N", ""), ("Z6E", "Deep Green", "vert_bouteille", "N", ""),
        ("Z5D", "Night Blue", "bleu_fonce", "N", ""), ("Z9Y", "Phantom Black", "noir", "N", ""), ("Z5B", "Stratos Blue", "bleu", "N", ""),
        ("Y7J", "Avus Silver", "argent", "N", _SL), ("N7S", "Daytona Grey", "gris_anthracite", "N", _SL), ("Z3M", "Misano Red", "rouge", "N", _SL),
    ]),
    "tt_8j_1": ("Audi", [Cible("TT", "8J", "1")], "2007-Audi-TT-UK.pdf", "Pricing and Specification Guide TT, édition 3, mai 2007 (MY2008)", 2007, [
        ("A2", "Brilliant black", "noir", "?", "Type non imprimé."), ("T9", "Ibis white", "blanc", "?", "Type non imprimé."), ("C8", "Brilliant red", "rouge", "?", "Type non imprimé."),
        ("P5", "Ice silver", "argent", "M", ""), ("F5", "Dolphin grey", "gris", "M", ""), ("8A", "Deep Sea blue", "bleu_fonce", "N", ""),
        ("9X", "Dakar beige", "beige", "M", ""), ("5Q", "Condor grey", "gris", "M", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""),
        ("2Y", "Mauritius blue", "bleu", "N", ""), ("L8", "Phantom black", "noir", "N", ""), ("M7", "Petrol blue", "bleu_fonce", "N", ""),
        ("9T", "Sahara silver", "argent", "M", ""),
    ]),
    "tt_8n": ("Audi", [Cible("TT", "8N", "1")], "2004-Audi-TT-Price-List-UK.pdf", "Liste de prix TT Coupé/Roadster, édition 5, juin 2004", 2004, [
        ("", "Brilliant Black", "noir", "U", ""), ("", "Brilliant Red", "rouge", "U", ""), ("", "Deep Green", "vert_bouteille", "N", ""),
        ("", "Dolomite Grey", "gris", "N", ""), ("", "Ebony Black", "noir", "N", ""), ("", "Glacier Blue", "bleu_clair", "N", ""),
        ("", "Mauritius Blue", "bleu", "N", ""), ("", "Moro Blue", "bleu_fonce", "N", ""), ("", "Silver", "argent", "M", ""),
        ("", "Avus Silver", "argent", "M", "Pas sur Roadster 150 PS au tarif normal."), ("", "Misano Red", "rouge", "N", "Pas sur Roadster 150 PS au tarif normal."),
    ]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK2.items() for code, nom, teinte, f, rem in lignes
]

_TNI = "Type non imprimé."
_NS5 = "Pas sur S5."
LISTES_UK3 = {
    "a5_8t_1": ("Audi", [Cible("A5", "8T", "1")], "2008-Audi-A5-S5-UK.pdf", "Pricing and Specification Guide A5 et S5, édition 5, juillet 2008 (MY2009)", 2008, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("C8", "Brilliant red", "rouge", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI),
        ("L8", "Phantom black", "noir", "N", ""), ("9T", "Sahara silver", "argent", "M", _NS5), ("9C", "Garnet red", "rouge_fonce", "M", ""),
        ("P5", "Ice silver", "argent", "M", ""), ("Q4", "Quartz grey", "gris", "M", ""), ("X5", "Meteor grey", "gris_anthracite", "N", ""),
        ("8A", "Deep Sea blue", "bleu_fonce", "N", ""), ("Q9", "Aruba blue", "bleu", "N", _NS5), ("3W", "Deep green", "vert_bouteille", "N", _NS5),
        ("T6", "Topaz blue", "bleu", "N", _NS5),
    ]),
    "s5_8t_1": ("Audi S", [Cible("S5", "8T", "1")], "2008-Audi-A5-S5-UK.pdf", "Pricing and Specification Guide A5 et S5, édition 5, juillet 2008 (MY2009)", 2008, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("C8", "Brilliant red", "rouge", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI),
        ("L8", "Phantom black", "noir", "N", ""), ("9C", "Garnet red", "rouge_fonce", "M", ""), ("P5", "Ice silver", "argent", "M", ""),
        ("Q4", "Quartz grey", "gris", "M", ""), ("X5", "Meteor grey", "gris_anthracite", "N", ""), ("8A", "Deep Sea blue", "bleu_fonce", "N", ""),
        ("5N", "Sprint blue", "bleu", "N", "S5 seulement."),
    ]),
    "s5_8t_1b": ("Audi S", [Cible("S5", "8T", "1")], "2011-Audi-A5-S5-UK.pdf", "Pricing and Specification Guide A5 et S5 Coupé, édition 6.0, octobre 2011", 2011, [
        ("1G", "Volcano red", "rouge_fonce", "M", "Teinte S5 Coupé (phase restylée)."),
        ("T0", "Prism silver", "argent", "S", "« Crystal effect » ; teinte S5 Coupé (phase restylée)."),
    ]),
    "a5_8t_2": ("Audi", [Cible("A5", "8T", "2")], "2011-Audi-A5-S5-UK.pdf", "Pricing and Specification Guide A5 et S5 Coupé, édition 6.0, octobre 2011", 2011, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI), ("C8", "Brilliant red", "rouge", "?", _TNI + " " + _NS5),
        ("6Y", "Daytona grey", "gris_anthracite", "N", _NS5), ("P5", "Ice silver", "argent", "M", ""), ("4U", "Teak brown", "marron", "M", _NS5),
        ("1R", "Lava Grey", "gris_anthracite", "N", ""), ("L8", "Phantom black", "noir", "N", ""), ("N9", "Misano red", "rouge", "N", _NS5),
        ("3A", "Shiraz red", "rouge_fonce", "M", _NS5), ("0D", "Cuvée silver", "argent", "M", _NS5),
        ("2Y", "Glacier white", "blanc", "M", "Peut-être S line seulement (mise en page ambiguë)."),
        ("W1", "Moonlight blue", "bleu_fonce", "M", "Peut-être S line seulement (mise en page ambiguë)."),
        ("S9", "Scuba blue", "bleu", "M", _NS5 + " Peut-être S line seulement (mise en page ambiguë)."),
        ("0C", "Monsoon grey", "gris", "M", "Peut-être S line seulement (mise en page ambiguë)."),
    ]),
    "r8_42_1": ("Audi", [Cible("R8", "42", "1")], "2008-Audi-R8-UK.pdf", "Pricing and Specification Guide R8, édition 3, août 2008 (MY2009) ; codes non imprimés", 2008, [
        ("", "Ibis white", "blanc", "?", _TNI + " Sideblade Ice silver."), ("", "Brilliant red", "rouge", "?", _TNI + " Sideblade Brilliant red."),
        ("", "Ice silver", "argent", "M", "Sideblade Apollo silver."), ("", "Jet blue", "bleu", "M", "Sideblade Ice silver."),
        ("", "Phantom black", "noir", "N", "Sideblade Lava grey."), ("", "Monterey green", "vert", "N", "Sideblade Deep green."),
        ("", "Daytona grey", "gris_anthracite", "N", "Sideblade Quartz grey."), ("", "Mugello blue", "bleu", "N", "Sideblade Night blue."),
    ]),
    "a8_d3": ("Audi", [Cible("A8", "D3", "1")], "2006-Audi-A8-Price-List-UK.pdf", "Liste de prix A8 et A8 L, édition 6, janvier 2006 (MY2006) ; codes non imprimés", 2006, [
        ("", "Brilliant Black", "noir", "?", _TNI), ("", "Akoya Silver", "argent", "M", ""), ("", "Oyster Grey", "gris_clair", "M", ""),
        ("", "Quartz Grey", "gris", "M", ""), ("", "Silver", "argent", "M", ""), ("", "Aqua Blue", "bleu", "N", ""),
        ("", "Aurora Blue", "bleu", "N", ""), ("", "Deep Green", "vert_bouteille", "N", ""), ("", "Night Blue", "bleu_fonce", "N", ""),
        ("", "Pearl Beige", "beige", "N", ""), ("", "Phantom Black", "noir", "N", ""),
    ]),
    "a8_d4_1": ("Audi", [Cible("A8", "D4", "1")], "2012-Audi-A8-UK.pdf", "Pricing and Specification Guide A8 et S8, édition 7.1, juin 2012 (MY2013)", 2012, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI), ("Q4", "Quartz grey", "gris", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("4N", "Oolong grey", "gris", "M", ""), ("T2", "Impala beige", "beige", "N", ""),
        ("3G", "Emerald black", "noir", "M", ""), ("2Y", "Glacier white", "blanc", "M", ""), ("L8", "Phantom black", "noir", "N", ""),
        ("P5", "Ice silver", "argent", "M", ""), ("4J", "Havanna black", "noir", "M", ""), ("7X", "Night blue", "bleu_fonce", "N", ""),
    ]),
    "s8_d4": ("Audi S", [Cible("S8", "D4", "1")], "2012-Audi-A8-UK.pdf", "Pricing and Specification Guide A8 et S8, édition 7.1, juin 2012 (MY2013)", 2012, [
        ("T0", "Prism silver", "argent", "S", "« Crystal effect » ; teinte S8."),
    ]),
    "q3_8u_1": ("Audi", [Cible("Q3", "8U", "1")], "2014-Audi-Q3-UK.pdf", "Pricing and Specification Guide Q3, édition 6.1, juin 2014", 2014, [
        ("A2", "Brilliant black", "noir", "U", "Type non imprimé (non métallisée)."), ("B4", "Shell white", "blanc", "U", "Type non imprimé (non métallisée)."),
        ("L5", "Floret silver", "argent", "M", ""), ("L7", "Platinum beige", "beige", "M", ""), ("S3", "Tundra brown", "marron", "M", ""),
        ("0E", "Mythos black", "noir", "M", ""), ("5F", "Cobalt blue", "bleu", "M", ""),
        ("N9", "Misano red", "rouge", "N", "Seulement avec peinture intégrale VJ1 (supplément sur SE)."), ("J0", "Samoa orange", "orange", "M", ""),
        ("0C", "Monsoon grey", "gris", "M", "Probablement seulement avec peinture intégrale VJ1 sur SE."), ("2Y", "Glacier white", "blanc", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "S line (mise en page peu claire)."),
    ]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK3.items() for code, nom, teinte, f, rem in lignes
]

_NS3, _NSQ5 = "Pas sur S3.", "Pas sur SQ5."
_BE = "Fait partie de la gamme réduite Black Edition."
_A3_09 = [
    ("T9", "Ibis white", "blanc", "?", _TNI + " " + _BE, True), ("9X", "Dakar beige", "beige", "M", "Sportback seulement. " + _NS3, False),
    ("A2", "Brilliant black", "noir", "?", _TNI + " " + _BE, True), ("C8", "Brilliant red", "rouge", "?", _TNI, True),
    ("X5", "Meteor grey", "gris_anthracite", "M", "", True), ("P5", "Ice silver", "argent", "M", "", True), ("5Q", "Condor grey", "gris", "M", "", True),
    ("5G", "Glass blue", "bleu", "N", _NS3, False), ("1R", "Lava grey", "gris_anthracite", "N", _NS3, False),
    ("9F", "Sphere blue", "bleu", "M", _NS3, False), ("Q9", "Aruba blue", "bleu", "N", _NS3, False),
    ("N9", "Misano red", "rouge", "N", "S line seulement. " + _NS3 + " " + _BE, False), ("3W", "Deep green", "vert_bouteille", "N", _NS3, False),
    ("1T", "Imola yellow", "jaune", "?", _TNI, True), ("9C", "Garnet red", "rouge_fonce", "N", _NS3, False),
    ("8A", "Deep sea blue", "bleu_fonce", "N", "", True), ("L8", "Phantom black", "noir", "N", _BE, True),
    ("3F", "Solar orange", "orange", "?", _TNI, True), ("U7", "Monza silver", "argent", "M", "S line seulement. " + _NS3 + " " + _BE, False),
]
_Q5_13 = [
    ("A2", "Brilliant black", "noir", "?", _TNI, True), ("T9", "Ibis white", "blanc", "?", _TNI, True), ("P5", "Ice silver", "argent", "M", "", True),
    ("L8", "Phantom black", "noir", "N", "", True), ("6Y", "Daytona grey", "gris_anthracite", "N", _NSQ5, False),
    ("1R", "Lava grey", "gris_anthracite", "N", "", True), ("4U", "Teak brown", "marron", "M", _NSQ5, False),
    ("2Y", "Glacier white", "blanc", "M", "", True), ("W1", "Moonlight blue", "bleu_fonce", "M", "", True),
    ("0D", "Cuvée silver", "argent", "M", _NSQ5, False), ("0C", "Monsoon grey", "gris", "M", "", True), ("S9", "Scuba blue", "bleu", "M", _NSQ5, False),
    ("1G", "Volcano red", "rouge_fonce", "M", "", True), ("G4", "Maya brown", "marron", "M", _NSQ5, False),
    ("K0", "Estoril blue", "bleu", "S", "« Crystal effect ».", True), ("H8", "Panther black", "noir", "S", "« Crystal effect ».", True),
]
LISTES_UK4 = {
    "tt_8s_1": ("Audi", [Cible("TT", "8S", "1")], "2014-Audi-TT-UK.pdf", "Pricing and Specification Guide nouvelle TT Coupé, édition 0.1, août 2014 (MY2015)", 2014, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI), ("Y1", "Tango red", "rouge", "M", ""),
        ("2Y", "Glacier white", "blanc", "M", ""), ("0C", "Monsoon grey", "gris", "M", ""), ("G3", "Nano grey", "gris", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "Associée à la finition S line."), ("0E", "Mythos black", "noir", "M", ""),
        ("L5", "Floret silver", "argent", "M", ""), ("S9", "Scuba blue", "bleu", "M", ""),
    ]),
    "q7_4m_1": ("Audi", [Cible("Q7", "4M", "1")], "2016-Audi-Q7-UK.pdf", "Pricing and Specification Guide nouvelle Q7, édition 2.0, janvier 2016", 2016, [
        ("A1", "Night black", "noir", "?", _TNI), ("0Q", "Pure white", "blanc", "?", _TNI), ("W3", "Argus brown", "marron", "M", ""),
        ("2Y", "Glacier white", "blanc", "M", ""), ("C7", "Ink blue", "bleu_fonce", "M", ""), ("2T", "Orca black", "noir", "M", ""),
        ("9Q", "Graphite grey", "gris_anthracite", "M", ""), ("N3", "Diamond beige", "beige", "M", ""), ("L5", "Floret silver", "argent", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "Optionnelle / S line."), ("E9", "Sepang blue", "bleu", "N", "Optionnelle / S line."),
    ]),
    "a3_8p_2": ("Audi", [Cible("A3", "8P", "2")], "2009-Audi-A3-S3-UK.pdf", "Pricing and Specification Guide A3 et S3, édition 3.1, avril 2009 (MY2010)", 2009,
                [l[:5] for l in _A3_09]),
    "s3_8p": ("Audi S", [Cible("S3", "8P", "1")], "2009-Audi-A3-S3-UK.pdf", "Pricing and Specification Guide A3 et S3, édition 3.1, avril 2009 (MY2010)", 2009,
              [l[:5] for l in _A3_09 if l[5]] + [("5N", "Sprint blue", "bleu", "N", "Code imprimé sans nom dans la rubrique S3 ; nom imprimé sans code ailleurs.")]),
    "q5_8r_2": ("Audi", [Cible("Q5", "8R", "2")], "2013-Audi-Q5-SQ5-UK.pdf", "Pricing and Specification Guide Q5 et nouveau SQ5, édition 4.0, mai 2013 (MY2014)", 2013,
                [l[:5] for l in _Q5_13]),
    "sq5_8r": ("Audi S", [Cible("SQ5", "8R", "1")], "2013-Audi-Q5-SQ5-UK.pdf", "Pricing and Specification Guide Q5 et nouveau SQ5, édition 4.0, mai 2013 (MY2014)", 2013,
               [l[:5] for l in _Q5_13 if l[5]]),
    "tt_rs_8j": ("Audi RS", [Cible("TT RS", "8J", "1")], "2012-Audi-TT-RS-UK.pdf", "Pricing and Specification Guide TT RS, édition 7.0, juin 2012 (MY2013)", 2012, [
        ("T9", "Ibis white", "blanc", "?", "Teinte de série ; type non imprimé."), ("M1", "Suzuka grey", "gris", "M", ""), ("E9", "Sepang blue", "bleu", "M", ""),
        ("N9", "Misano red", "rouge", "N", ""), ("H8", "Panther black", "noir", "S", "« Crystal effect »."), ("6Y", "Daytona grey", "gris_anthracite", "N", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("U7", "Monza silver", "argent", "M", ""),
    ]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK4.items() for code, nom, teinte, f, rem in lignes
]

_NCOD = " ; codes non imprimés"
_DISP = "Disponibilité par modèle illisible dans le document."
LISTES_UK5 = {
    "a1_8x_1": ("Audi", [Cible("A1", "8X", "1")], "2010-Audi-A1-UK.pdf", "Pricing and Specification Guide A1, juin 2010 (MY2011)", 2010, [
        ("Y5", "Amalfi white", "blanc", "U", "« Gloss »."), ("A2", "Brilliant black", "noir", "U", "« Gloss »."), ("3A", "Shiraz red", "rouge_fonce", "M", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("S9", "Scuba blue", "bleu", "M", ""), ("9F", "Sphere blue", "bleu", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "S line seulement."), ("U4", "Cumulus blue", "bleu_clair", "U", "« Gloss » ; en supplément."),
        ("N9", "Misano red", "rouge", "N", ""), ("P5", "Ice silver", "argent", "M", ""), ("4U", "Teak brown", "marron", "M", ""),
    ]),
    "a7_4g_1": ("Audi", [Cible("A7", "4G", "1")], "2011-Audi-A7-Sportback-UK.pdf", "Pricing and Specification Guide A7 Sportback, édition 3.0, mai 2011 (MY2012)", 2011, [
        ("A2", "Brilliant black", "noir", "?", _TNI), ("T9", "Ibis white", "blanc", "?", _TNI), ("6Y", "Daytona grey", "gris_anthracite", "N", ""),
        ("P5", "Ice silver", "argent", "M", ""), ("4N", "Oolong grey", "gris", "M", ""), ("L8", "Phantom black", "noir", "N", ""),
        ("T2", "Impala beige", "beige", "N", ""), ("9C", "Garnet red", "rouge_fonce", "N", ""),
        ("Y7", "Dakota grey", "gris", "M", "Rubrique S line (mise en page peu claire)."), ("Q4", "Quartz grey", "gris", "M", "Rubrique S line (mise en page peu claire)."),
        ("4J", "Havanna black", "noir", "M", "Rubrique S line (mise en page peu claire)."), ("W1", "Moonlight blue", "bleu_fonce", "M", ""),
        ("2Y", "Glacier white", "blanc", "M", ""),
    ]),
    "a4_b6": ("Audi", [Cible("A4", "B6", "1")], "2004-Audi-A4-Price-List-UK.pdf", "Liste de prix A4 Saloon/Avant, édition 4, avril 2004" + _NCOD, 2004, [
        ("", "Arctic White", "blanc", "?", _TNI + " Pas sur S4."), ("", "Brilliant Black", "noir", "?", _TNI), ("", "Brilliant Blue", "bleu", "?", _TNI + " Pas sur 1.8T S line ni S4."),
        ("", "Brilliant Red", "rouge", "?", _TNI), ("", "Akoya Silver", "argent", "M", _DISP), ("", "Atlas Grey", "gris", "M", _DISP),
        ("", "Canvas Beige", "beige", "M", _DISP), ("", "Crystal Blue", "bleu_clair", "M", _DISP), ("", "Dolphin Grey", "gris", "M", _DISP),
        ("", "Imola Yellow", "jaune", "M", _DISP + " Imprimée sous « metallic »."), ("", "Nogaro Blue", "bleu", "M", _DISP), ("", "Silver", "argent", "M", _DISP),
        ("", "Avus Silver", "argent", "N", _DISP), ("", "Cherry Red", "rouge_fonce", "N", _DISP), ("", "Ebony Black", "noir", "N", _DISP),
        ("", "Goodwood Green", "vert_bouteille", "N", _DISP), ("", "Deep Green", "vert_bouteille", "N", _DISP), ("", "Mauritius Blue", "bleu", "N", _DISP),
        ("", "Misano Red", "rouge", "N", _DISP), ("", "Moro Blue", "bleu_fonce", "N", _DISP),
    ]),
    "a4_b7": ("Audi", [Cible("A4", "B7", "1")], "2006-Audi-A4-Price-List-UK.pdf", "Liste de prix A4 et S4 Saloon/Avant, février 2006 (MY2006)" + _NCOD, 2006, [
        ("", "Brilliant Black", "noir", "?", _TNI), ("", "Brilliant Blue", "bleu", "?", _TNI), ("", "Brilliant Red", "rouge", "?", _TNI),
        ("", "Avus Silver", "argent", "N", _DISP), ("", "Akoya Silver", "argent", "N", _DISP + " Imprimée « pearl effect »."), ("", "Dakar Beige", "beige", "M", _DISP),
        ("", "Deep Green", "vert_bouteille", "N", _DISP), ("", "Dolphin Grey", "gris", "M", _DISP), ("", "Garnet Red", "rouge_fonce", "N", _DISP),
        ("", "Imola Yellow", "jaune", "?", _DISP + " " + _TNI), ("", "Liquid Blue", "bleu", "M", _DISP), ("", "Silver", "argent", "M", _DISP),
        ("", "Mauritius Blue", "bleu", "N", _DISP), ("", "Misano Red", "rouge", "N", _DISP), ("", "Moro Blue", "bleu_fonce", "N", _DISP),
        ("", "Phantom Black", "noir", "N", _DISP), ("", "Quartz Grey", "gris", "M", _DISP), ("", "Sprint Blue", "bleu", "N", _DISP),
    ]),
    "a2_8z": ("Audi", [Cible("A2", "8Z", "1")], "2005-Audi-A2-Price-List-UK.pdf", "Liste de prix A2, édition 2, mars 2005" + _NCOD, 2005, [
        ("", "Arctic White", "blanc", "?", _TNI), ("", "Brilliant Black", "noir", "?", _TNI), ("", "Brilliant Blue", "bleu", "?", _TNI), ("", "Brilliant Red", "rouge", "?", _TNI),
        ("", "Akoya Silver", "argent", "M", ""), ("", "Cobalt Blue", "bleu", "M", ""), ("", "Crystal Blue", "bleu_clair", "M", ""), ("", "Dolphin Grey", "gris", "M", ""),
        ("", "Silver", "argent", "M", ""), ("", "Cherry Red", "rouge_fonce", "N", ""), ("", "Deep Green", "vert_bouteille", "N", ""),
        ("", "Ebony Black", "noir", "N", ""), ("", "Mauritius Blue", "bleu", "N", ""),
        ("", "Imola Yellow", "jaune", "?", "Teinte « Colour Storm » (série spéciale) ; " + _TNI), ("", "Misano Red", "rouge", "N", "Teinte « Colour Storm » (série spéciale)."),
        ("", "Sprint Blue", "bleu", "N", "Teinte « Colour Storm » (série spéciale)."),
    ]),
    "rs4_b7": ("Audi RS", [Cible("RS4", "B7", "1")], "2007-Audi-RS-4-UK.pdf", "Pricing and Specification Guide RS 4, édition 6, mars 2007", 2007, [
        ("1T", "Imola yellow", "jaune", "?", "N° de peinture Y1C ; " + _TNI + " Cabriolet : capote noire seulement."),
        ("5B", "Silver", "argent", "M", "N° de peinture Y7W."), ("5W", "Mugello blue", "bleu", "N", "N° de peinture Z5E."),
        ("5N", "Sprint blue", "bleu", "N", "N° de peinture Z5F ; Cabriolet : capote noire ou bleue."),
        ("L8", "Phantom black", "noir", "N", "N° de peinture Z9Y ; Cabriolet : capote noire ou rouge."),
        ("6Y", "Daytona grey", "gris_anthracite", "N", "N° de peinture Z7S ; Cabriolet : capote noire ou rouge."),
        ("3W", "Deep green", "vert_bouteille", "N", "N° de peinture Z6E ; Cabriolet : capote noire ou rouge."),
        ("C2", "Avus silver", "argent", "N", "N° de peinture Y7J."), ("N9", "Misano red", "rouge", "N", "N° de peinture Z3M ; Cabriolet : capote noire seulement."),
    ]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK5.items() for code, nom, teinte, f, rem in lignes
]

_FA["X"] = "mate"
_CRY = "« Crystal effect »."
_MAT = "Mate ; délai de livraison allongé."
_NS7, _NS1 = "Pas sur S7.", "Pas sur S1."
_A1_15 = [
    ("B4", "Shell white", "blanc", "U", "« Gloss ». " + _NS1, "A"), ("A2", "Brilliant black", "noir", "U", "« Gloss ».", "AS"),
    ("3A", "Shiraz red", "rouge_fonce", "M", _NS1, "A"), ("S9", "Scuba blue", "bleu", "M", "", "AS"),
    ("6Y", "Daytona grey", "gris_anthracite", "N", "S line et S1 seulement.", "AS"), ("0E", "Mythos black", "noir", "M", "", "AS"),
    ("N9", "Misano red", "rouge", "N", "", "AS"), ("D2", "Utopia blue", "bleu", "M", _NS1, "A"), ("2Y", "Glacier white", "blanc", "M", "", "AS"),
    ("L5", "Floret silver", "argent", "M", "", "AS"), ("G3", "Nano grey", "gris", "M", "", "AS"),
    ("E9", "Sepang blue", "bleu", "N", "S1 seulement.", "S"), ("L1", "Vegas yellow", "jaune", "U", "« Gloss » ; S1 seulement.", "S"),
]
_A7_13 = [
    ("A2", "Brilliant black", "noir", "?", _TNI, True), ("T9", "Ibis white", "blanc", "?", _TNI, True), ("P5", "Ice silver", "argent", "M", "", True),
    ("Y7", "Dakota grey", "gris", "M", _NS7, False), ("4N", "Oolong grey", "gris", "M", "", True), ("L8", "Phantom black", "noir", "N", "", True),
    ("T2", "Impala beige", "beige", "N", _NS7, False), ("Q4", "Quartz grey", "gris", "M", "", True), ("4J", "Havanna black", "noir", "M", "", True),
    ("9C", "Garnet red", "rouge_fonce", "N", _NS7, False), ("W1", "Moonlight blue", "bleu_fonce", "M", "", True), ("2Y", "Glacier white", "blanc", "M", "", True),
    ("3W", "Deep green", "vert_bouteille", "N", _NS7, False), ("6Y", "Daytona grey", "gris_anthracite", "N", _NS7, False),
]
LISTES_UK6 = {
    "rs4_b8": ("Audi RS", [Cible("RS4", "B8", "1")], "2012-Audi-RS4-Avant-UK.pdf", "Pricing and Specification Guide RS 4 Avant, édition 1.0, juin 2012 (MY2013)", 2012, [
        ("T9", "Ibis white", "blanc", "?", "Teinte de série ; " + _TNI), ("H8", "Panther black", "noir", "S", _CRY), ("T0", "Prism silver", "argent", "S", _CRY),
        ("M1", "Suzuka grey", "gris", "M", ""), ("L8", "Phantom black", "noir", "N", ""), ("N9", "Misano red", "rouge", "N", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("E9", "Sepang blue", "bleu", "N", ""),
    ]),
    "rs6_c7": ("Audi RS", [Cible("RS6", "C7", "1")], "2014-Audi-RS6-Avant-UK.pdf", "Pricing and Specification Guide RS 6 Avant, édition 3.2, juin 2014", 2014, [
        ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("N9", "Misano red", "rouge", "N", ""), ("T0", "Prism silver", "argent", "S", _CRY),
        ("I6", "Daytona grey matt", "gris_anthracite", "X", _MAT), ("L8", "Phantom black", "noir", "N", ""),
        ("T3", "Nardo grey", "gris", "?", _TNI), ("H8", "Panther black", "noir", "S", _CRY),
    ]),
    "rs7_4g": ("Audi RS", [Cible("RS7", "4G", "1")], "2013-Audi-RS7-Sportback-UK.pdf", "Pricing and Specification Guide RS 7 Sportback, édition 0.1, août 2013 (MY2014)", 2013, [
        ("M1", "Suzuka grey", "gris", "M", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("N9", "Misano red", "rouge", "N", ""),
        ("T0", "Prism silver", "argent", "S", _CRY), ("L8", "Phantom black", "noir", "N", ""), ("T9", "Ibis white", "blanc", "?", _TNI),
        ("T3", "Nardo grey", "gris", "?", _TNI), ("H8", "Panther black", "noir", "S", _CRY), ("K0", "Estoril blue", "bleu", "S", _CRY),
        ("I6", "Daytona grey matt", "gris_anthracite", "X", _MAT),
    ]),
    "rsq3_8u": ("Audi RS", [Cible("RS Q3", "8U", "1")], "2015-Audi-RS-Q3-UK.pdf", "Pricing and Specification Guide RS Q3, édition 0.1, janvier 2015", 2015, [
        ("B4", "Shell white", "blanc", "U", "Teinte de série."), ("E9", "Sepang blue", "bleu", "N", ""), ("F7", "Hainan blue", "bleu", "M", ""),
        ("2Y", "Glacier white", "blanc", "M", ""), ("N9", "Misano red", "rouge", "N", ""), ("L5", "Floret silver", "argent", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("0E", "Mythos black", "noir", "M", ""),
    ]),
    "s7_4g": ("Audi S", [Cible("S7", "4G", "1")], "2013-Audi-A7-S7-Sportback-UK.pdf", "Pricing and Specification Guide A7 et S7 Sportback, édition 2.0, mai 2013 (MY2014)", 2013,
              [l[:5] for l in _A7_13 if l[5]]),
    "a1_8x_2": ("Audi", [Cible("A1", "8X", "2")], "2015-Audi-A1-S1-UK.pdf", "Pricing and Specification Guide A1 et S1, édition 2.0, avril 2015 (MY2016)", 2015,
                [l[:5] for l in _A1_15 if "A" in l[5]]),
    "s1_8x_2": ("Audi S", [Cible("S1", "8X", "2")], "2015-Audi-A1-S1-UK.pdf", "Pricing and Specification Guide A1 et S1, édition 2.0, avril 2015 (MY2016)", 2015,
                [l[:5] for l in _A1_15 if "S" in l[5]]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK6.items() for code, nom, teinte, f, rem in lignes
]

LISTES_UK7 = {
    "rs5_8t": ("Audi RS", [Cible("RS5", "8T", "1")], "2010-Audi-RS5-Coupe-UK.pdf", "Pricing and Specification Guide RS 5, édition 1.0, juin 2010 (MY2011)", 2010, [
        ("T9", "Ibis white", "blanc", "?", "Teinte de série ; " + _TNI), ("M1", "Suzuka grey", "gris", "M", ""), ("U7", "Monza silver", "argent", "M", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("N9", "Misano red", "rouge", "N", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", ""),
        ("E9", "Sepang blue", "bleu", "N", ""), ("H8", "Panther black", "noir", "S", _CRY),
    ]),
    "rs6_c6": ("Audi RS", [Cible("RS6", "C6", "1")], "2009-Audi-RS-6-Dec-09-UK.pdf", "Pricing and Specification Guide RS 6, décembre 2009", 2009, [
        ("U7", "Monza silver", "argent", "M", ""), ("E9", "Sepang blue", "bleu", "N", ""), ("3R", "Monterey green", "vert", "N", ""),
        ("L8", "Phantom black", "noir", "N", ""), ("N9", "Misano red", "rouge", "N", ""), ("6Y", "Daytona grey", "gris_anthracite", "N", ""),
        ("5W", "Mugello blue", "bleu", "N", ""),
    ]),
}
COULEURS += [
    Couleur(marque, code, nom, teinte, _FA[f], cibles, XR_A.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XRA}.", rem) if x))
    for cle, (marque, cibles, fichier, libelle, annee, lignes) in LISTES_UK7.items() for code, nom, teinte, f, rem in lignes
]

COULEURS += [
    Couleur("Audi RS", code, nom, teinte, _FA[f], [Cible("RS3", "8V", "1")], XR_A.format("2016-Audi-RS-3-Sportback-UK.pdf"), annees=(2016, None),
            remarques=" ".join(x for x in ("Pricing and Specification Guide RS 3 Sportback, édition 2.0, janvier 2016" + _XRA + ".", rem) if x))
    for code, nom, teinte, f, rem in [
        ("T3", "Nardo grey", "gris", "?", "Teinte de série ; " + _TNI), ("0E", "Mythos black", "noir", "M", "Pas avec les coques de rétroviseur noir brillant (6FJ)."),
        ("Y6", "Catalunya red", "rouge", "M", ""), ("2Y", "Glacier white", "blanc", "M", ""), ("L5", "Floret silver", "argent", "M", ""),
        ("6Y", "Daytona grey", "gris_anthracite", "N", ""), ("E9", "Sepang blue", "bleu", "N", ""),
        ("H8", "Panther black", "noir", "S", _CRY + " Pas avec les coques de rétroviseur noir brillant (6FJ)."),
    ]
]
