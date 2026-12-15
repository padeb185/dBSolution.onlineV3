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

COULEURS = [
    Couleur(marque, code, nom, teinte, fin, cibles, SRC[cle], annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Audi Suisse).", rem) if x))
    for cle, (marque, cibles, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, fin, rem in lignes
]
