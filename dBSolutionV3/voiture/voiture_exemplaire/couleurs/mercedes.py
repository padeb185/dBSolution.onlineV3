# -*- coding: utf-8 -*-
"""
Mercedes-Benz — listini prezzi officiels de Mercedes-Benz Italia (« Listino in vigore dal … »), section « Vernici » :
code peinture Mercedes à trois chiffres (quatre sur le VLE, gamme utilitaires), nom italien et catégorie
(pastello, metallizzata, MANUFAKTUR, magno). Relus en décembre 2026.
Seul le listino VLE vient du site presse de Mercedes-Benz Italia (media.mercedes-benz.it) ; les autres sont des
copies du listino officiel publiées par des concessionnaires ou des sites spécialisés (motorsud.com, sgommo.it,
motori.quotidiano.net) : signalé dans la remarque de chaque couleur.
Rapprochement avec le référentiel (d'après la date du listino) :
  • Classe A (01/07/2025) → W177 phase 2 ; CLA con tecnologia EQ (29/04/2025) → CLA C174 ;
  • Classe C Berlina FL (25/08/2026) → W206 phase 2 ; GLC Elettrica (21/10/2025) → GLC électrique X540 ;
  • Nuova GLE SUV (27/05/2026) → GLE V167 phase 3 ; Nuova Classe S (30/01/2026) → W223 phase 2 ;
  • Nuova VLE (23/07/2026) → VLE VAN.EA.
Finition : pastello et MANUFAKTUR « standard » → unie ; metallizzata → métallisée ; magno → mate.
Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

FIN = {"U": "unie", "M": "metallisee", "X": "mate"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "classe_a": ([Cible("Classe A", "W177", "2")], "https://www.motorsud.com/upload/docs/cars/15/classe-a-fatto-68f753360642a.pdf",
                 "Listino Classe A in vigore dal 01/07/2025 (copie publiée par le concessionnaire Motorsud)", 2025, [
        ("149", "Bianco polare", "blanc", "U", ""), ("696", "Nero notte", "noir", "U", ""),
        ("191", "Nero cosmo", "noir", "M", ""), ("787", "Grigio montagna", "gris", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""),
        ("662", "Grigio montagna magno MANUFAKTUR", "gris", "X", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", "Semble réservé à l'option 36P (lecture de la mise en page)."),
    ]),
    "cla": ([Cible("CLA", "C174")], "https://motori.quotidiano.net/wp-content/uploads/2025/04/listino-nuova-cla-con-tecnologia-eq-c174-29042025-29042025.pdf",
            "Listino Nuova CLA con tecnologia EQ in vigore dal 29/04/2025 (copie publiée par motori.quotidiano.net)", 2025, [
        ("696", "Nero notte", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("191", "Nero cosmo", "noir", "M", ""), ("809", "Clear Blue", "bleu_clair", "M", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", ""),
        ("957", "Nero cosmo magno", "noir", "X", "Seulement avec P19 (Edition 1)."),
    ]),
    "classe_c": ([Cible("Classe C", "W206", "2")], "https://www.sgommo.it/listini/2026-Mercedes-Classe-C-Berlina-FL_.pdf",
                 "Listino Classe C Berlina FL in vigore dal 25/08/2026 (copie publiée par sgommo.it)", 2026, [
        ("040", "Nero", "noir", "U", "De série."), ("149", "Bianco polare", "blanc", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("689", "Argento lavanda", "argent", "M", "Argent à reflets lavande."),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("970", "Blu spettrale", "bleu", "M", "Pas avec 174 ni 274."),
        ("981", "Grigio moody sky metallizzato", "gris", "M", ""),
        ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "glc_el": ([Cible("GLC électrique", "X540")], "https://www.sgommo.it/listini/2025_glc_elettrica_.pdf",
               "Listino GLC Elettrica in vigore dal 21/10/2025 (copie publiée par sgommo.it)", 2025, [
        ("040", "Nero", "noir", "U", "De série."), ("149", "Bianco polare", "blanc", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("842", "Blu sodalite", "bleu", "M", ""), ("809", "Clear Blue", "bleu_clair", "M", ""),
        ("689", "Argento lavanda", "argent", "M", "Argent à reflets lavande."),
        ("885", "Bianco opalite (metallizzato) MANUFAKTUR", "blanc", "M", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", ""),
        ("993", "Rosso Patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "gle": ([Cible("GLE", "V167", "3")], "https://www.motorsud.com/upload/docs/cars/29/listino-nuova-gle-suv-v167-27052026-28072026-6a6ade6deca23.pdf",
            "Listino Nuova GLE SUV in vigore dal 27/05/2026 (copie publiée par le concessionnaire Motorsud)", 2026, [
        ("040", "Nero", "noir", "U", "De série."), ("149", "Bianco polare", "blanc", "U", ""),
        ("489", "Dark petrol", "bleu_fonce", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("842", "Blu sodalite", "bleu", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""),
        ("032", "Blu mystic metallizzato MANUFAKTUR", "bleu", "M", "Seulement avec P17 et 950."),
        ("190", "Grigio silicio standard MANUFAKTUR", "gris", "U", "Seulement avec P17 et 950."),
        ("385", "Blu Costa Azzurra chiaro metallizzato MANUFAKTUR", "bleu_clair", "M", "Seulement avec P17 et 950."),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("886", "Ireland mid green metallic MANUFAKTUR", "vert", "M", "Seulement avec P17 et 950."),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("659", "Bianco opalite magno MANUFAKTUR", "blanc", "X", ""),
        ("734", "Argento high-tech magno MANUFAKTUR", "argent", "X", ""),
    ]),
    "classe_s": ([Cible("Classe S", "W223", "2")], "https://www.sgommo.it/listini/2026-Classe-S_.pdf",
                 "Listino Nuova Classe S in vigore dal 30/01/2026 (copie publiée par sgommo.it)", 2026, [
        ("040", "Nero", "noir", "U", ""), ("715", "Warmgrey", "gris", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("771", "Marrone velluto", "marron", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("992", "Grigio selenite", "gris", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("989", "Verde smeraldo", "vert", "M", ""),
        ("595", "Blu nautico", "bleu_fonce", "M", ""), ("188", "Verde silver", "vert", "M", ""),
        ("660", "Rosso rubellite metallizzato MANUFAKTUR", "rouge_fonce", "M", ""),
        ("802", "Oro kalahari metallizzato MANUFAKTUR", "or", "M", "Pas avec les intérieurs 214, 408, 524, 824."),
        ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", "Pas avec les intérieurs 214, 524, 824."),
    ]),
    "vle": ([Cible("VLE", "VAN.EA")], "https://media.mercedes-benz.it/download/6a1268ed-2ecd-4591-ad63-f4a6a9034dd2/listino_vle_23072026agg20072026completo.pdf",
            "Listino Nuova VLE 23 luglio 2026 (Mercedes-Benz Italia, site presse)", 2026, [
        ("9145", "Bianco artico", "blanc", "U", "De série selon la version."),
        ("3993", "MANUFACTURE Rosso Patagonia metallizzato", "rouge", "M", ""),
        ("5595", "Blu Nautico metallizzato", "bleu_fonce", "M", ""),
        ("7831", "Grigio grafite metallizzato", "gris_anthracite", "M", ""),
        ("8771", "Marrone velvet metallizzato", "marron", "M", ""),
        ("9197", "Nero ossidiana metallizzato", "noir", "M", ""),
        ("9922", "Argento high-tech metallizzato", "argent", "M", ""),
    ]),
}

COULEURS = [
    Couleur("Mercedes-Benz", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
