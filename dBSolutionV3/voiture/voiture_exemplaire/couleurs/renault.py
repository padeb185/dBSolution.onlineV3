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
