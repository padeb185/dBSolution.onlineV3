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

COULEURS = [
    Couleur(marque, code, nom, teinte, fin, cibles, SRC[cle], annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Audi Suisse).", rem) if x))
    for cle, (marque, cibles, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, fin, rem in lignes
]
