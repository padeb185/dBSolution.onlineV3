# -*- coding: utf-8 -*-
"""
Renault — listini prezzi officiels de Renault Italia (cdn.group.renault.com/ren/it/listini/…), tableau des
« tinte » : code peinture Renault (trois caractères : 369, GNE, KQG…), nom italien, disponibilité par version.
Relus en décembre 2026. Ce code est celui de la peinture Renault (repris sur l'étiquette du véhicule).
Seules les paires code + nom imprimées ensemble sont reprises. Exceptions signalées « à vérifier » :
  • Clio : le tableau extrait donne les codes dans un ordre et les noms dans le même ordre, sans les relier ; la
    correspondance est reconstituée et recoupée avec le listino Twingo (GNE, NPU, DQP, KQG, 369 explicites) ;
    RQH « blu iron » et KQJ « grigio aviation » ne sont recoupés que par une note de jantes d'un autre listino Renault.
  • Twingo : le code de série EQD est imprimé sans nom ; « giallo mango » figure seul sur la ligne voisine.
  • Renault 4 : GNE est imprimé sans nom (nero etoilé sur tous les autres listini).
Non repris : codes sans nom (Renault 5 : DQL, QNC ; Renault 4 : CNZ, RQU), codes bicolores (Y…, X…), dont le
listino ne relie pas les noms ; Austral, Captur, Espace (listini illisibles ou introuvables).
Finition : seul le bianco ghiaccio (369) est dit « opaca » par Renault ; les autres → non précisée.
Rapprochement : Clio (14-12-2026) → Clio VI ; Twingo e-tech (04/12/2026), Renault 5 e-tech (05/11/2026),
Renault 4 e-tech (22/10/2026) → plate-forme AmpR Small.
"""
from . import Cible, Couleur

IT = "https://cdn.group.renault.com/ren/it/listini/{}.pdf"

# clé : (cibles, fichier, libellé, année, [(code, nom, teinte, remarque)])
LISTES = {
    "clio": ([Cible("Clio", "VI")], "nuova-clio", "Listino Clio del 14-12-2026", 2026, [
        ("DQP", "verde assoluto", "vert", "Teinte sans supplément en evolution et techno."),
        ("369", "bianco ghiaccio", "blanc", "Sans supplément en esprit Alpine."),
        ("RQH", "blu iron", "bleu", ""), ("GNE", "nero etoilé", "noir", ""),
        ("KQG", "grigio scisto", "gris", ""), ("KQJ", "grigio aviation", "gris", "Teinte spéciale."),
        ("NPU", "rosso assoluto", "rouge", "Teinte spéciale."),
    ]),
    "twingo": ([Cible("Twingo", "AmpR Small")], "twingo", "Listino Twingo e-tech electric del 04/12/2026", 2026, [
        ("EQD", "giallo mango", "jaune", "Teinte de série."),
        ("GNE", "nero étoilé", "noir", ""), ("NPU", "rosso assoluto", "rouge", ""),
        ("DQP", "verde assoluto", "vert", ""), ("KQG", "grigio scisto", "gris", ""),
        ("369", "bianco ghiaccio", "blanc", ""),
    ]),
    "r5": ([Cible("5 E-Tech", "AmpR Small")], "renault-5", "Listino Renault 5 e-tech electric del 05/11/2026", 2026, [
        ("EQJ", "giallo pop!", "jaune", "Pas en Roland Garros."),
        ("RRE", "blu notturno", "bleu_fonce", "Techno seulement."),
        ("KQG", "grigio scisto", "gris", "Pas en Roland Garros."),
        ("NNP", "rosso passion", "rouge", "Pas en Roland Garros."),
        ("GNE", "nero etoilé", "noir", "De série en Roland Garros."),
    ]),
    "r4": ([Cible("4 E-Tech", "AmpR Small")], "renault-4", "Listino Renault 4 e-tech electric del 22/10/2026", 2026, [
        ("GNE", "nero etoilé", "noir", ""),
        ("369", "bianco ghiaccio", "blanc", "Pas en Roland Garros."),
        ("KPW", "grigio road", "gris", "Pas en Roland Garros."),
        ("RRP", "verde hauts-de-france", "vert", "Techno seulement."),
        ("NPF", "rosso carminio", "rouge_fonce", "Pas en Roland Garros."),
    ]),
}

VERIF = {
    ("clio", "*"): "Correspondance code/nom reconstituée (tableau du listino Clio mal extrait).",
    ("twingo", "EQD"): "Code EQD imprimé sans nom ; « giallo mango » lu sur la ligne voisine.",
    ("r4", "GNE"): "Code GNE imprimé sans nom sur le listino Renault 4.",
}

COULEURS = [
    Couleur("Renault", code, nom, teinte, "unie" if code == "369" else "non_precisee", cibles, IT.format(fichier),
            annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Renault Italia).", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)) or VERIF.get((cle, "*")),) if v])
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, rem in lignes
]

# --- Extension 2000+ (décembre 2026) : Preislisten officielles de Renault Österreich (cdn.group.renault.com/ren/at) ---
# Tableau « Farben / Polsterungen » : code peinture Renault + nom allemand + catégorie (Uni / Metallic / Spezial).
# Les codes bicolores (toit Black-Pearl : X…, Y…, Z…) ne sont pas repris, comme pour les listini italiens.
AT = "https://cdn.group.renault.com/ren/at/renaultat/downloadcenter/{}"
FIN_AT = {"U": "unie", "M": "metallisee", "S": "speciale"}
# clé : (cibles, chemin, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES_AT = {
    "austral": ([Cible("Austral", "HCB", "1")], "austral/neuer-austral-preisliste.pdf",
                "Preisliste Renault Austral, Datenstand 22.04.2025", 2025, [
        ("GNE", "Black-Pearl", "noir", "M", ""), ("KQG", "Schiefer-Grau", "gris", "M", ""),
        ("RRS", "Südsee-Blau", "bleu", "S", ""), ("NNP", "Dezir-Rot", "rouge", "S", ""),
        ("QNC", "Perlmutt-Weiß", "blanc_nacre", "S", "Teinte de série d'après la liste."),
    ]),
    "grand_scenic": ([Cible("Scénic", "JFA", "1")], "scenic/grandscenic-preisliste.pdf",
                     "Preisliste Renault Grand Scénic, Datenstand 13.01.2023", 2023, [
        ("369", "Gletscher-Weiß", "blanc", "U", "Pas en Executive."), ("GNE", "Black-Pearl", "noir", "M", ""),
        ("KNG", "Cassio-Grau", "gris", "M", "Pas en Executive."), ("D69", "Platin-Grau", "gris_clair", "M", "Pas en Executive."),
        ("QNC", "Perlmutt-Weiß", "blanc_nacre", "S", "Pas en Executive."),
    ]),
    "clio_bf2": ([Cible("Clio", "BF", "2")], "clio/clio-e-tech-preisliste.pdf",
                 "Preisliste Renault Clio, Datenstand 16.07.2025", 2025, [
        ("369", "Gletscher-Weiß", "blanc", "U", ""), ("GNE", "Black-Pearl", "noir", "M", ""),
        ("EQB", "Valencia-Orange", "orange", "M", ""), ("RQH", "Iron-Blau", "bleu", "S", ""),
        ("KQJ", "Rafal-Grau", "gris", "S", ""), ("KQG", "Schiefer-Grau", "gris", "S", ""),
    ]),
    "rafale": ([Cible("Rafale", "RHN", "1")], "rafale/preisliste-rafale.pdf",
               "Preisliste Renault Rafale, Datenstand 01.07.2025", 2025, [
        ("GNE", "Black-Pearl", "noir", "M", "Pas en Hypnotic."), ("KQG", "Schiefer-Grau", "gris", "M", "Pas en Hypnotic."),
        ("QNC", "Perlmutt-Weiß", "blanc_nacre", "S", "Pas en Hypnotic."),
        ("RRK", "Gipfel-Blau", "bleu", "S", "Esprit Alpine et Atelier Alpine seulement."),
    ]),
    "talisman": ([Cible("Talisman", "L2M", "2")], "talisman/talisman-preisliste.pdf",
                 "Preisliste Renault Talisman (Lagerfahrzeuge), Datenstand 01.04.2022 ; codes non lisibles, noms seuls", 2022, [
        ("", "Gletscher-Weiss", "blanc", "U", ""), ("", "Cassio-Grau", "gris", "M", ""),
        ("", "Highland-Grau", "gris", "M", ""), ("", "Cosmos-Blau", "bleu_fonce", "M", ""),
        ("", "Black-Pearl", "noir", "M", ""), ("", "Baltikum-Grau", "gris", "S", ""),
        ("", "Kastanien-Rot", "rouge_fonce", "S", ""), ("", "Perlmutt-Weiß", "blanc_nacre", "S", ""),
    ]),
}
LISTES_AT.update({
    "captur_hjb2": ([Cible("Captur", "HJB", "2")], "captur/captur-preisliste.pdf",
                    "Preisliste Renault Captur, Datenstand 15.05.2025 ; codes non imprimés par teinte, noms seuls", 2025, [
        ("", "Perlmutt-Weiß", "blanc_nacre", "U", "Donnée « Standard-Lackierung » par la liste."),
        ("", "Black-Pearl", "noir", "M", ""), ("", "Cassio-Grau", "gris", "M", ""),
        ("", "Rafal-Grau", "gris", "S", ""), ("", "Dezir-Rot", "rouge", "S", ""), ("", "Iron-Blau", "bleu", "S", ""),
    ]),
    "megane_b9a2": ([Cible("Mégane", "B9A", "2")],
                    "https://www.sueverkruep.de/renault/wp-content/uploads/sites/3/2023/09/Megane-preisliste_September_2023.pdf",
                    "Preisliste Renault Mégane 5-Türer & Grandtour (Renault Österreich), Datenstand 23.08.2023 ; copie publiée par le concessionnaire Süverkrüp", 2023, [
        ("369", "Gletscher-Weiß", "blanc", "U", ""), ("GNE", "Black-Pearl", "noir", "M", ""),
        ("KQA", "Highland-Grau", "gris", "M", ""), ("KPN", "Titanium-Grau", "gris", "M", ""),
        ("RQH", "Iron-Blau", "bleu", "S", ""),
    ]),
    "arkana_ljl": ([Cible("Arkana", "LJL", "1")], "https://vogl-auto.at/app/uploads/2024/10/PL_Arkana-20240408.pdf",
                   "Preisliste Der neue Renault Arkana (Renault Österreich), Datenstand 08.04.2024 ; copie publiée par le concessionnaire Vogl", 2024, [
        ("QXB", "Schnee-Weiß", "blanc", "U", "Pas en Esprit Alpine."), ("KAD", "Graphit-Grau", "gris_anthracite", "M", ""),
        ("GXA", "Onyx-Schwarz", "noir", "S", "Pas avec le toit noir."), ("QXD", "Kyanit-Weiß", "blanc", "S", ""),
        ("NNP", "Dezir-Rot", "rouge", "S", "Sans supplément en Esprit Alpine."),
        ("RRF", "Sansibar-Blau", "bleu", "S", ""), ("RRE", "Nacht-Blau", "bleu_fonce", "S", ""),
    ]),
    "zoe_x10_2": ([Cible("Zoe", "X10", "2")], "https://cdn.group.renault.com/ren/de/product-plans/zoe-b10-ph2-/REND-A-064409-Zoe_1a_RZ_www.pdf",
                  "Preisliste Renault Zoe E-Tech gültig ab 22.07.2022 (Renault Deutschland) ; noms seuls", 2022, [
        ("", "Arktis-Weiß", "blanc", "U", ""), ("", "Aquamarin-Blau", "bleu_clair", "M", ""),
        ("", "Blueberry Violett", "violet", "M", ""), ("", "Black-Pearl-Schwarz", "noir", "S", ""),
        ("", "DeZir-Rot", "rouge", "S", ""), ("", "Dolomit-Grau", "gris", "S", ""), ("", "Nacht-Blau", "bleu_fonce", "S", ""),
    ]),
    "scenic_etech": ([Cible("Scénic E-Tech", "RHN", "1")],
                     "https://professional.auto-motor-und-sport.de/static-download/news/11726288/Preisliste_Scenic_E-Tech_0901.pdf",
                     "Preisliste Renault Scenic E-Tech gültig ab 09.01.2024 (Renault Deutschland ; copie publiée par auto motor und sport) ; noms seuls", 2024, [
        ("", "DeZir-Rot", "rouge", "U", "Donnée « Standard-Lackierung » ; pas en Esprit Alpine."),
        ("", "Perlmutt-Weiß", "blanc_nacre", "M", ""), ("", "Black-Pearl-Schwarz", "noir", "S", ""),
        ("", "Dolomit-Grau", "gris", "S", "Pas en Evolution."), ("", "Nacht-Blau", "bleu_fonce", "S", "Techno et Iconic seulement."),
    ]),
})
COULEURS += [
    Couleur("Renault", code, nom, teinte, FIN_AT[f], cibles, chemin if chemin.startswith("https") else AT.format(chemin),
            annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{'' if chemin.startswith('https') else ' (Renault Österreich)'}.", rem) if x))
    for cle, (cibles, chemin, libelle, annee, lignes) in LISTES_AT.items() for code, nom, teinte, f, rem in lignes
]

# --- Brochures Renault UK de la Clio III phase 2 (2009 et 2011) : code peinture imprimé (NM / MI / MP) ---
_RFIN = {"NM": "unie", "MI": "metallisee", "MP": "nacree"}
_RTYP = {"NM": "« Non-Metallic Supergloss ».", "MI": "« Metallic Illusion ».", "MP": "« Metallic Pearlescent »."}
_CLIO11 = "https://xr793.com/wp-content/uploads/2022/12/2011-Renault-Clio-1-UK.pdf"
_CLIO09 = "https://manualmachine.com/renault/cliogt/10291826-user-manual"
COULEURS += [
    Couleur("Renault", code, nom, teinte, _RFIN[t], [Cible("Clio", "R", "2")], src, annees=(annee, None),
            remarques=f"{libelle} ; noms anglais. {_RTYP[t]}")
    for code, nom, teinte, t, src, libelle, annee in [
        ("KNG", "Oyster Grey", "gris", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("HNK", "Stone", "beige", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("369", "Glacier White", "blanc", "NM", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("727", "Capsicum Red", "rouge", "NM", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("D69", "Mercury", "argent", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("J47", "Tempest", "gris_anthracite", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("NNJ", "Ruby Red", "rouge_fonce", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("676", "Pearl Black", "noir", "MP", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("RNA", "Extreme Blue", "bleu", "MI", _CLIO11, "Brochure Renault Clio UK, juillet 2011 (copie publiée par xr793.com)", 2011),
        ("DNQ", "Pistachio", "vert_clair", "MI", _CLIO09, "Brochure Renault « Clio 2009 » UK (copie publiée par manualmachine.com)", 2009),
        ("RNT", "Malta Blue", "bleu", "MI", _CLIO09, "Brochure Renault « Clio 2009 » UK (copie publiée par manualmachine.com)", 2009),
        ("RNL", "Nightwatch Blue", "bleu_fonce", "MI", _CLIO09, "Brochure Renault « Clio 2009 » UK (copie publiée par manualmachine.com)", 2009),
    ]
]
