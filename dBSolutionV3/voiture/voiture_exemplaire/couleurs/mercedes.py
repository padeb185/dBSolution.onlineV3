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

FIN = {"U": "unie", "M": "metallisee", "X": "mate", "?": "non_precisee"}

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

# --- Lot 2 (décembre 2026) : autres listini Mercedes-Benz Italia, copies publiées par le concessionnaire Motorsud -----
_MS = "https://www.motorsud.com/upload/docs/cars/{}"
_MSL = " (copie publiée par le concessionnaire Motorsud)"
_PU = {"040": ("Nero", "noir"), "149": ("Bianco polare", "blanc"), "696": ("Nero notte", "noir")}
LISTES.update({
    "classe_e": ([Cible("Classe E", "W214")], _MS.format("4/listino-classe-e-berlina-6a019880322ba.pdf"),
                 "Listino Classe E Berlina W214 in vigore dal 08/04/2026" + _MSL, 2026, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("188", "Verde silver", "vert", "M", ""), ("197", "Nero ossidiana", "noir", "M", ""),
        ("595", "Blu nautico", "bleu_fonce", "M", ""), ("771", "Marrone velluto", "marron", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("659", "Bianco opalite magno MANUFAKTUR", "blanc", "X", "Versions AMG seulement."),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("993", "Rosso Patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "cle": ([Cible("CLE", "C236")], _MS.format("164/cle-coupe-68f898f068525.pdf"),
            "Listino CLE in vigore dal 07/10/2025" + _MSL, 2025, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""), ("914", "Giallo sole", "jaune", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("831", "Grigio grafite", "gris_anthracite", "M", "Seulement avec DQ8."),
        ("922", "Argento high-tech", "argent", "M", ""), ("970", "Blu spettrale", "bleu", "M", "Pas avec 104, 204, 207, 804."),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", "Seulement avec DQ8."),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", "Seulement avec 524."),
        ("593", "Blu spettrale magno MANUFAKTUR", "bleu", "X", "Pas avec 251, 804, 887."),
    ]),
    "glc": ([Cible("GLC", "X254")], _MS.format("28/listino-glc-suv-69e5d1db6eaed.pdf"),
            "Listino GLC SUV X254 del 01/04/2026" + _MSL, 2026, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("188", "Verde silver", "vert", "M", ""), ("197", "Nero ossidiana", "noir", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("970", "Blu spettrale", "bleu", "M", "Pas avec 104, 194, 294, 297, 804."),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", "Seulement avec 524."),
        ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", "Seulement avec 524."),
        ("734", "Argento high-tech magno MANUFAKTUR", "argent", "X", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", "Seulement avec 524 ; pas avec 104, 194, 294, 804."),
    ]),
    "classe_b": ([Cible("Classe B", "W247", "2")], _MS.format("7/classe-b-68f747ff600ea.pdf"),
                 "Listino Classe B W247 in vigore dal 01/07/2025" + _MSL, 2025, [
        ("149", "Bianco polare", "blanc", "U", ""), ("696", "Nero notte", "noir", "U", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("191", "Nero cosmo", "noir", "M", ""),
        ("787", "Grigio montagna", "gris", "M", ""), ("662", "Grigio Montagna magno MANUFAKTUR", "gris", "X", ""),
        ("993", "Rosso patagonia MANUFAKTUR", "rouge", "M", ""),
    ]),
    "eqa": ([Cible("EQA", "H243", "2")], _MS.format("26/listino-eqa-69a96ada9c8de.pdf"),
            "Listino EQA H243 del 15/01/2026" + _MSL, 2026, [
        ("696", "Nero notte", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("787", "Grigio montagna", "gris", "M", ""), ("191", "Nero cosmo", "noir", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""),
        ("662", "Grigio montagna magno MANUFAKTUR", "gris", "X", "Seulement avec 524."),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "eqb": ([Cible("EQB", "X243", "2")], _MS.format("109/eqb-68f9e9a26715c.pdf"),
            "Listino EQB X243 in vigore dal 01/07/2025" + _MSL, 2025, [
        ("696", "Nero notte", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("787", "Grigio montagna", "gris", "M", ""), ("191", "Nero cosmo", "noir", "M", ""),
        ("970", "Blu spettrale", "bleu", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("662", "Grigio montagna magno MANUFAKTUR", "gris", "X", "Seulement avec 524."),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "eqe": ([Cible("EQE", "V295")], _MS.format("114/listino-eqe-69e5d0c82de75.pdf"),
            "Listino EQE V295 del 08/04/2026" + _MSL, 2026, [
        ("149", "Bianco polare", "blanc", "U", ""), ("040", "Nero", "noir", "U", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("842", "Blu sodalite", "bleu", "M", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("831", "Grigio grafite", "gris_anthracite", "M", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("659", "Bianco opalite magno MANUFAKTUR", "blanc", "X", ""),
    ]),
    "eqs": ([Cible("EQS", "V297", "2")], _MS.format("84/eqs-68f884be83b69.pdf"),
            "Listino EQS V297 in vigore dal 07/10/2025" + _MSL, 2025, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("346", "Nero onice", "noir", "M", ""),
        ("595", "Blu nautico", "bleu_fonce", "M", ""), ("771", "Marrone velluto", "marron", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("842", "Blu sodalite", "bleu", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("934", "Blu vintage MANUFAKTUR", "bleu", "U", ""),
        ("677", "Oro kalahari magno MANUFAKTUR", "or", "X", ""),
        ("660", "Rosso rubellite metallizzato MANUFAKTUR", "rouge_fonce", "M", ""),
        ("385", "Blu costa azzurra metallizzato MANUFAKTUR", "bleu_clair", "M", ""),
        ("190", "Grigio silicio MANUFAKTUR", "gris", "U", ""), ("056", "Nero notte magno MANUFAKTUR", "noir", "X", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("993", "Rosso patagonia MANUFAKTUR", "rouge", "M", ""), ("818", "Grigio grafite magno MANUFAKTUR", "gris_anthracite", "X", ""),
    ]),
    "gla": ([Cible("GLA", "H247", "2")], _MS.format("42/gla-68f9e3fecde30.pdf"),
            "Listino GLA H247 in vigore dal 08/07/2025" + _MSL, 2025, [
        ("149", "Bianco polare", "blanc", "U", ""), ("696", "Nero notte", "noir", "U", ""),
        ("191", "Nero cosmo", "noir", "M", ""), ("787", "Grigio montagna", "gris", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("662", "Grigio montagna magno MANUFAKTUR", "gris", "X", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", ""), ("993", "Rosso Patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "eqe_suv": ([Cible("EQE SUV", "X294")], _MS.format("159/eqe-suv-68f9dfbb5af01.pdf"),
                "Listino EQE SUV X294 del 14/10/2025" + _MSL, 2025, [
        ("149", "Bianco polare", "blanc", "U", ""), ("040", "Nero", "noir", "U", ""),
        ("992", "Grigio selenite metallizzato", "gris", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("771", "Marrone velluto", "marron", "M", ""),
        ("842", "Blu sodalite", "bleu", "M", ""), ("956", "Grigio alpi MANUFAKTUR", "gris", "U", ""),
        ("799", "Bianco diamante bright MANUFAKTUR", "blanc_nacre", "M", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
    ]),
    "eqs_suv": ([Cible("EQS SUV", "X296")], _MS.format("126/eqs-suv-68f9e5619e1b3.pdf"),
                "Listino EQS SUV X296 del 14/10/2025" + _MSL, 2025, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""),
        ("197", "Nero ossidiana", "noir", "M", ""), ("771", "Marrone velvet", "marron", "M", ""),
        ("842", "Blu sodalite", "bleu", "M", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("992", "Grigio selenite", "gris", "M", ""), ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("956", "Grigio alpi MANUFAKTUR", "gris", "U", ""), ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
    "gls": ([Cible("GLS", "X167", "3")], _MS.format("30/nuova-gls-x167-15102026-6ae1bc2b6b345.pdf"),
            "Listino Nuova GLS X167 del 15/10/2026" + _MSL, 2026, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", ""), ("489", "Dark petrol", "bleu_fonce", "U", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("197", "Nero ossidiana", "noir", "M", ""),
        ("842", "Blu sodalite", "bleu", "M", ""), ("831", "Grigio grafite", "gris_anthracite", "M", ""),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("190", "Grigio silicio MANUFAKTUR", "gris", "U", "Seulement avec 950."),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
        ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M", ""),
        ("385", "Blu costa azzurra metallizzato MANUFAKTUR", "bleu_clair", "M", "Seulement avec 950."),
        ("032", "Blu mystic metallizzato MANUFAKTUR", "bleu", "M", "Seulement avec 950."),
        ("886", "Ireland mid green metallic MANUFAKTUR", "vert", "M", ""),
        ("659", "Bianco opalite magno MANUFAKTUR", "blanc", "X", ""),
        ("734", "Argento high-tech magno MANUFAKTUR", "argent", "X", ""),
    ]),
    "glb_new": ([Cible("GLB", "MMA")], _MS.format("27/listino-nuova-glb-x248-14072026-14072026-6a59d72ebe414.pdf"),
                "Listino Nuova GLB X248 del 14/07/2026" + _MSL, 2026, [
        ("696", "Nero notte", "noir", "U", ""), ("341", "Aquamint standard", "turquoise", "U", ""),
        ("149", "Bianco polare", "blanc", "U", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("809", "Blu limpido", "bleu_clair", "M", ""), ("191", "Nero cosmo", "noir", "M", ""),
        ("957", "Nero cosmo magno MANUFAKTUR", "noir", "X", "Seulement avec P19."),
        ("993", "Rosso patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
        ("956", "Grigio alpi standard MANUFAKTUR", "gris", "U", ""),
    ]),
    "classe_v": ([Cible("Classe V", "W447", "3")], _MS.format("56/classe-v-68f9ee114387b.pdf"),
                 "Listino Nuova Classe V del 01/07/2025" + _MSL, 2025, [
        ("9147", "Bianco Artico", "blanc", "U", "Teinte de base."),
        ("5389", "Blu acciaio", "bleu", "?", ""), ("3589", "Rosso Giove", "rouge", "?", ""),
        ("9197", "Nero ossidiana", "noir", "M", "Avec PS2 (AMG Line)."),
        ("9922", "Argento hightech", "argent", "M", "Avec PS2 (AMG Line)."),
        ("7831", "Grigio scuro grafite", "gris_anthracite", "M", "Avec PS2 (AMG Line)."),
        ("5842", "Blu sodalite", "bleu", "M", "Avec PS2 (AMG Line)."),
        ("1802", "Oro del Kalahari", "or", "?", "Avec PS2 (AMG Line)."),
        ("7956", "Grigio alpino", "gris", "?", "Avec PS2 (AMG Line)."),
        ("5934", "Blu vintage", "bleu", "?", ""),
        ("3334", "Rosso giacinto", "rouge_fonce", "?", "Avec PS2 (AMG Line)."),
    ]),
})
# Classe G (WN465, listino del 23/06/2026) : liste reprise sans la teinte bicolore 2FA
_G = [("149", "Bianco polare", "blanc", "U"), ("040", "Nero", "noir", "U"), ("914", "Giallo sole", "jaune", "U"),
      ("992", "Grigio selenite", "gris", "M"), ("989", "Verde smeraldo", "vert", "M"), ("896", "Blu brillante", "bleu", "M"),
      ("859", "Argento mojave", "argent", "M"), ("197", "Nero ossidiana", "noir", "M"), ("775", "Argento iridio", "argent", "M"),
      ("842", "Blu sodalite", "bleu", "M"), ("054", "Grigio Monza magno AMG", "gris", "X"), ("376", "Verde chiaro magno AMG", "vert_clair", "X"),
      ("885", "Bianco opalite metallizzato MANUFAKTUR", "blanc", "M"), ("823", "Rosso giacinto magno MANUFAKTUR", "rouge_fonce", "X"),
      ("271", "Marrone citrino magno MANUFAKTUR", "marron", "X"), ("996", "Rosso giacinto metallizzato MANUFAKTUR", "rouge_fonce", "M"),
      ("255", "Verde oliva MANUFAKTUR metallizzato", "vert_olive", "M"), ("026", "Blu mare metallizzato MANUFAKTUR", "bleu", "M"),
      ("660", "Rosso rubellite metallizzato MANUFAKTUR", "rouge_fonce", "M"), ("056", "Nero notte magno MANUFAKTUR", "noir", "X"),
      ("051", "Platino magno MANUFAKTUR", "argent", "X"), ("795", "Grigio manganite metallizzato shape magno MANUFAKTUR", "gris_anthracite", "X"),
      ("041", "Grafite metallizzato MANUFAKTUR", "gris_anthracite", "M"), ("464", "Sabbia del deserto MANUFAKTUR", "beige", "?"),
      ("693", "Beige travertino metallizzato MANUFAKTUR", "beige", "M"), ("904", "Blu scuro MANUFAKTUR", "bleu_fonce", "?"),
      ("162", "Blu mare del sud metallizzato MANUFAKTUR", "bleu", "M"), ("963", "Grigio indio metallizzato MANUFAKTUR", "gris", "M"),
      ("164", "Verde oliva scuro magno MANUFAKTUR", "vert_olive", "X"), ("124", "Grigio classic MANUFAKTUR", "gris", "?"),
      ("934", "Blu vintage MANUFAKTUR", "bleu", "?"), ("825", "Verde intenso MANUFAKTUR", "vert", "?"),
      ("964", "Hyper blu magno MANUFAKTUR", "bleu", "X"), ("658", "Arancione rame magno MANUFAKTUR", "orange", "X"),
      ("677", "Oro kalahari magno MANUFAKTUR", "or", "X"), ("659", "Bianco opalite magno MANUFAKTUR", "blanc", "X"),
      ("644", "Blu brillante magno MANUFAKTUR", "bleu", "X"), ("739", "Verde oliva magno MANUFAKTUR", "vert_olive", "X"),
      ("591", "Blu mari del sud magno MANUFAKTUR", "bleu", "X"), ("201", "Crema MANUFAKTUR", "creme", "?"),
      ("470", "Colorado Beige MANUFAKTUR", "beige", "?"), ("880", "Verde Agave", "vert", "?")]
LISTES["classe_g"] = ([Cible("Classe G", "W463A", "2")], _MS.format("31/listino-classe-g-wn465-23062026-23062026-6a59d7ea7318d.pdf"),
                      "Listino Classe G (WN465) del 23/06/2026" + _MSL + " ; liste interrompue après le code 880 dans la copie", 2026,
                      [(c, n, t, f, "") for c, n, t, f in _G])

# --- Lot 3 : générations précédentes (listini officiels Mercedes-Benz Italia ; liste suisse via le concessionnaire Merbag) ---
LISTES.update({
    "classe_c_w206_1": ([Cible("Classe C", "W206", "1")], "https://media.mercedes-benz.it/download/1008697/c-4.pdf",
                        "Listino Classe C Berlina W206 in vigore dal 30/03/2021 (Mercedes-Benz Italia)", 2021, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco Polare", "blanc", "U", ""),
        ("890", "Blu cavansite metallizzato", "bleu_fonce", "M", ""), ("859", "Argento Mojave", "argent", "M", ""),
        ("197", "Nero Ossidiana", "noir", "M", ""), ("992", "Grigio selenite metallizzato", "gris", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("970", "Blu spettrale", "bleu", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""), ("996", "Rosso giacinto metallizzato designo", "rouge_fonce", "M", ""),
        ("885", "Bianco opalite bright designo", "blanc", "M", ""), ("297", "Grigio Selenite magno designo", "gris", "X", ""),
    ]),
    "cla_c118": ([Cible("CLA", "C118")], "https://media.mercedes-benz.it/download/1134993/listino-cla-coupe-c118-01102021-01022022.pdf",
                 "Listino CLA Coupé C118 in vigore dal 01/10/2021, aggiornato al 01/02/2022 (Mercedes-Benz Italia)", 2021, [
        ("914", "Giallo sole", "jaune", "U", ""), ("696", "Nero notte", "noir", "U", ""), ("149", "Bianco Polare", "blanc", "U", ""),
        ("191", "Nero cosmo", "noir", "M", ""), ("667", "Blue Denim", "bleu", "M", ""), ("787", "Grigio montagna", "gris", "M", ""),
        ("144", "Digital white", "blanc_nacre", "M", ""), ("817", "Rose' gold metallizzato", "or", "M", ""),
        ("775", "Argento Iridio", "argent", "M", ""), ("662", "Grigio Montagna magno MANUFAKTUR", "gris", "X", ""),
        ("993", "Rosso patagonia MANUFAKTUR", "rouge", "M", ""),
    ]),
    "classe_e_w213_2": ([Cible("Classe E", "W213", "2")], "https://www.merbag.ch/media/vuqddmwd/e-class-ws213-price-list-it.pdf",
                        "Listino prezzi Mercedes-Benz Svizzera Classe E Berlina e Station Wagon al 01/02/2023 (copie publiée par le concessionnaire Merbag)", 2023, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", "De série."),
        ("197", "Nero ossidiana", "noir", "M", ""), ("831", "Grigio grafite", "gris_anthracite", "M", ""),
        ("859", "Argento mojave", "argent", "M", ""), ("799", "Bianco diamante bright MANUFAKTUR", "blanc_nacre", "M", ""),
        ("297", "Grigio selenite magno MANUFAKTUR", "gris", "X", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("992", "Grigio selenite", "gris", "M", ""), ("996", "Rosso giacinto metallizzato MANUFAKTUR", "rouge_fonce", "M", "Peut-être réservée à l'AMG E 63 (renvoi ambigu dans la liste)."),
        ("595", "Nautico blu", "bleu_fonce", "M", ""), ("593", "Blu spettrale magno MANUFAKTUR", "bleu", "X", ""),
    ]),
})

# --- Lot 4 : compactes et SUV, générations précédentes ---
_COMPACT_1 = [("696", "Nero notte", "noir", "U", ""), ("149", "Bianco Polare", "blanc", "U", ""),
              ("817", "Rose' gold metallizzato", "or", "M", ""), ("144", "Digital white", "blanc_nacre", "M", ""),
              ("191", "Nero cosmo", "noir", "M", ""), ("787", "Grigio montagna", "gris", "M", ""),
              ("775", "Argento Iridio", "argent", "M", "")]
LISTES.update({
    "gla_h247_1": ([Cible("GLA", "H247", "1")], "https://media.mercedes-benz.it/download/984327/gla-3.pdf",
                   "Listino GLA H247 in vigore dal 20/10/2020 (Mercedes-Benz Italia)", 2020, _COMPACT_1 + [
        ("667", "Blue Denim", "bleu", "M", ""), ("993", "Rosso patagonia designo", "rouge", "M", ""),
        ("662", "Grigio Montagna magno designo", "gris", "X", ""),
    ]),
    "glb_x247_2": ([Cible("GLB", "X247", "2")], "https://media.mercedes-benz.it/download/ed08ccb8-6c45-463a-9f7f-723ef7e39571/listino-nuova-glb-x247-11052023-11052023.pdf",
                   "Listino Nuova GLB X247 in vigore dal 11/05/2023 (Mercedes-Benz Italia)", 2023, _COMPACT_1 + [
        ("993", "Rosso patagonia MANUFAKTUR", "rouge", "M", ""),
        ("662", "Grigio Montagna magno MANUFAKTUR", "gris", "X", "Seulement avec 524."),
    ]),
    "glc_x253_2": ([Cible("GLC", "X253", "2")], "https://www.merbag.ch/media/1cvnqptu/xc253-glc-price-list-it_2022-03-25.pdf",
                   "Listino prezzi Mercedes-Benz Svizzera GLC SUV e Coupé al 01/02/2022 (copie publiée par le concessionnaire Merbag)", 2022, [
        ("040", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", "De série."),
        ("197", "Nero ossidiana", "noir", "M", ""), ("970", "Blu spettrale", "bleu", "M", ""),
        ("831", "Grigio grafite", "gris_anthracite", "M", ""), ("992", "Grigio selenite", "gris", "M", ""),
        ("297", "Grigio selenite magno designo", "gris", "X", "Seulement avec 524."),
        ("799", "Bianco diamante bright designo", "blanc_nacre", "M", ""),
        ("996", "Rosso giacinto metallizzato designo", "rouge_fonce", "M", ""),
        ("890", "Blu cavansite", "bleu_fonce", "M", ""), ("859", "Argento mojave", "argent", "M", ""),
        ("922", "Argento high-tech", "argent", "M", ""),
    ]),
    "classe_a_w177_1": ([Cible("Classe A", "W177", "1")], "https://www.merbag.ch/media/elwh25by/a-class-wv177-price-list-it_2022-03-11.pdf",
                        "Listino prezzi Mercedes-Benz Svizzera Classe A Compatta e Berlina al 01/02/2022 (copie publiée par le concessionnaire Merbag)", 2022, [
        ("696", "Nero", "noir", "U", ""), ("149", "Bianco polare", "blanc", "U", "De série."),
        ("914", "Giallo solare", "jaune", "U", ""), ("191", "Nero cosmo", "noir", "M", ""),
        ("144", "Bianco digitale", "blanc_nacre", "M", ""), ("667", "Blu denim", "bleu", "M", ""),
        ("787", "Grigio mountain", "gris", "M", ""), ("662", "Grigio mountain magno MANUFAKTUR", "gris", "X", ""),
        ("775", "Argento iridio", "argent", "M", ""), ("817", "Oro rosa", "or", "M", ""),
        ("993", "Rosso Patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
    ]),
})

# --- Lot 5 : listes suisses 2022-2023 (copies publiées par le concessionnaire Merbag) ---
_MB = "https://www.merbag.ch/media/{}"
_MBL = " (copie publiée par le concessionnaire Merbag)"
_COMPACT_CH = [("149", "Bianco polare", "blanc", "U", "De série."), ("696", "Nero", "noir", "U", ""),
               ("667", "Blu denim", "bleu", "M", ""), ("775", "Argento iridio", "argent", "M", ""),
               ("144", "Bianco digitale", "blanc_nacre", "M", ""), ("787", "Grigio mountain", "gris", "M", ""),
               ("191", "Nero cosmo", "noir", "M", ""), ("817", "Oro rosé", "or", "M", ""),
               ("993", "Rosso Patagonia metallizzato MANUFAKTUR", "rouge", "M", ""),
               ("662", "Grigio mountain magno MANUFAKTUR", "gris", "X", "")]
LISTES.update({
    "gle_v167_1": ([Cible("GLE", "V167", "1")], _MB.format("caahfwzn/gle-suv-v167-price-list-it.pdf"),
                   "Listino prezzi Mercedes-Benz Svizzera GLE SUV del 21/06/2022" + _MBL, 2022, [
        ("040", "Nero", "noir", "U", ""), ("922", "Argento high-tech", "argent", "M", ""),
        ("859", "Argento mojave", "argent", "M", ""), ("149", "Bianco polare", "blanc", "U", "De série."),
        ("989", "Verde smeraldo", "vert", "M", ""), ("197", "Nero ossidiana", "noir", "M", ""),
        ("992", "Grigio selenite", "gris", "M", ""), ("890", "Blu cavansite", "bleu_fonce", "M", ""),
        ("799", "Bianco diamante bright designo", "blanc_nacre", "M", ""),
        ("996", "Rosso giacinto metallizzato designo", "rouge_fonce", "M", ""),
    ]),
    "classe_b_w247_1": ([Cible("Classe B", "W247", "1")], _MB.format("ttunv101/b-class-w247-price-list-it.pdf"),
                        "Listino prezzi Mercedes-Benz Svizzera Classe B al 20/04/2022" + _MBL, 2022, _COMPACT_CH),
    "eqa_h243_1": ([Cible("EQA", "H243", "1")], _MB.format("ql1mu5wc/eqa-h243-price-list-it.pdf"),
                   "Listino prezzi Mercedes-Benz Svizzera EQA in vigore dal 12/05/2022" + _MBL, 2022, _COMPACT_CH),
    "eqb_x243_1": ([Cible("EQB", "X243", "1")], _MB.format("k00kar5c/eqb-x243-price-list-it.pdf"),
                   "Listino prezzi Mercedes-Benz Svizzera EQB in vigore dal 10/05/2023" + _MBL, 2023, _COMPACT_CH),
    "eqs_v297_1": ([Cible("EQS", "V297", "1")], _MB.format("gyunsfzt/eqs-v297-price-list-it.pdf"),
                   "Listino prezzi Mercedes-Benz Svizzera EQS in vigore dal 05/10/2022" + _MBL, 2022, [
        ("040", "Nero", "noir", "U", "Pas avec 519A/C35/P19/U66."), ("595", "Blu marino", "bleu_fonce", "M", "Pas avec 519A/C35/P19/U66."),
        ("922", "Argento high-tech", "argent", "M", ""), ("149", "Bianco polare", "blanc", "U", "Pas avec 519A/C35/P19/U66."),
        ("197", "Nero ossidiana", "noir", "M", ""), ("831", "Grigio grafite", "gris_anthracite", "M", "Pas avec 519A/C35/P19/U66."),
        ("346", "Nero onice", "noir", "M", "Pas avec 519A/C35/P19/U66."), ("842", "Blu sodalite", "bleu", "M", ""),
        ("996", "Rosso giacinto metallizzato MANUFAKTUR", "rouge_fonce", "M", "Pas avec 18R/519A/C35/P19/U66."),
        ("799", "Bianco diamante bright MANUFAKTUR", "blanc_nacre", "M", ""),
        ("297", "Grigio selenite magno MANUFAKTUR", "gris", "X", ""),
    ]),
})

# --- Lot 6 : Classe C W205 phase 2 (Preisliste Mercedes-Benz Deutschland, copie publiée par le concessionnaire Süverkrüp) ---
LISTES["classe_c_w205_2"] = ([Cible("Classe C", "W205", "2")],
    "https://www.sueverkruep.de/mercedes-benz/wp-content/uploads/sites/2/2019/07/Mercedes-Benz-Preisliste-C-Klasse-Limousine-W205.pdf",
    "Preisliste C-Klasse Limousine W205 gültig ab 09.01.2020 (copie publiée par le concessionnaire Süverkrüp)", 2020, [
    ("040", "Schwarz", "noir", "U", ""), ("149", "Polarweiß", "blanc", "U", ""),
    ("197", "Obsidianschwarz", "noir", "M", ""), ("775", "Iridiumsilber", "argent", "M", ""),
    ("831", "Graphitgrau", "gris_anthracite", "M", ""), ("859", "Mojavesilber", "argent", "M", ""),
    ("890", "Cavansitblau", "bleu_fonce", "M", ""), ("896", "Brillantblau", "bleu", "M", ""),
    ("992", "Selenitgrau", "gris", "M", ""), ("799", "designo Diamantweiß bright", "blanc_nacre", "M", ""),
    ("996", "designo Hyazinthrot metallic", "rouge_fonce", "M", ""),
])

COULEURS = [
    Couleur("Mercedes-Benz", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

# --- Listes de prix Mercedes-Benz UK et fiche Mercedes-Benz Australie, copies publiées par xr793.com (code à 3 chiffres) ---
_FM = {"U": "unie", "M": "metallisee", "S": "speciale", "?": "non_precisee"}
_MBX = "https://xr793.com/wp-content/uploads/{}"
LISTES_MB_UK = {
    "cl_c216": ([Cible("CL", "C216", "1")], "2022/12/2013-Mercedes-Benz-CL-Class-Price-List-UK.pdf", "Liste de prix CL-Class Coupé UK, 1er juin 2013", 2013, [
        ("040", "Black", "noir", "U", ""), ("183", "Magnetite Black", "noir", "M", ""), ("197", "Obsidian Black", "noir", "M", ""),
        ("228", "Cornetite Blue", "bleu_fonce", "M", ""), ("370", "Andorite Grey", "gris_anthracite", "M", ""), ("474", "Peridot Brown", "marron", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("792", "Palladium Silver", "argent", "M", ""), ("799", "Diamond White", "blanc", "M", "En supplément."),
        ("890", "Cavansite Blue", "bleu_fonce", "M", ""), ("988", "Diamond Silver", "argent", "M", ""),
    ]),
    "c_w204_2": ([Cible("Classe C", "W204", "2")], "2024/03/2013-Mercedes-Benz-C-Class-Saloon-Estate-UK.pdf", "Brochure et liste C-Class Saloon/Estate UK, 2013", 2013, [
        ("040", "Black", "noir", "U", ""), ("149", "Polar White", "blanc", "U", ""), ("590", "Fire Opal", "rouge", "U", ""),
        ("183", "Magnetite Black", "noir", "M", ""), ("197", "Obsidian Black", "noir", "M", ""), ("526", "Dolomite Brown", "marron", "M", ""),
        ("755", "Tenorite Grey", "gris_anthracite", "M", ""), ("775", "Iridium Silver", "argent", "M", ""), ("792", "Palladium Silver", "argent", "M", ""),
        ("890", "Cavansite Blue", "bleu_fonce", "M", ""), ("988", "Diamond Silver", "argent", "M", ""),
        ("799", "Diamond White", "blanc", "S", "« Special metallic »."),
    ]),
    "e_w212_2": ([Cible("Classe E", "W212", "2")], "2022/12/2013-Mercedes-Benz-E-Class-Saloon-UK.pdf",
                 "Brochure et liste E-Class Saloon UK, non datée (2013, phase restylée d'après les teintes)", 2013, [
        ("040", "Black", "noir", "U", "Pas sur AMG Sport ni E 63 AMG."), ("149", "Polar White", "blanc", "U", ""),
        ("799", "Diamond White", "blanc", "?", "En supplément ; type peu lisible."), ("755", "Tenorite Grey", "gris_anthracite", "?", "Type peu lisible."),
        ("197", "Obsidian Black", "noir", "M", ""), ("585", "Covelline Blue", "bleu", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
        ("988", "Diamond Silver", "argent", "M", ""), ("996", "Hyacinth Red", "rouge_fonce", "?", "En supplément ; type peu lisible."),
        ("775", "Iridium Silver", "argent", "M", ""), ("792", "Palladium Silver", "argent", "M", ""),
    ]),
    "a_w176_1": ([Cible("Classe A", "W176", "1")], "2023/10/2013-Mercedes-Benz-A-Class-Specs-AUS.pdf",
                 "Fiche d'équipement A-Class Mercedes-Benz Australie, 2013 ; disponibilité des métallisées illisible", 2013, [
        ("589", "Jupiter Red", "rouge", "U", ""), ("650", "Cirrus White", "blanc", "U", ""), ("696", "Night Black", "noir", "U", ""),
        ("162", "South Seas Blue", "bleu", "M", ""), ("191", "Cosmos Black", "noir", "M", ""), ("761", "Polar Silver", "argent", "M", ""),
        ("787", "Mountain Grey", "gris", "M", ""), ("893", "Monolith Grey", "gris_anthracite", "M", ""), ("894", "Universe Blue", "bleu_fonce", "M", ""),
        ("895", "Canyon Beige", "beige", "M", ""),
    ]),
}
COULEURS += [
    Couleur("Mercedes-Benz", code, nom, teinte, _FM[f], cibles, _MBX.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (copie publiée par xr793.com) ; noms anglais.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_MB_UK.items() for code, nom, teinte, f, rem in lignes
]

# --- CLS Coupé C257 restylé : tarif Mercedes-Benz Suisse au 17 mai 2022 (copie publiée par le concessionnaire Merbag) ---
_CLS = "https://www.merbag.ch/media/vzibbho4/c257-cls-coupe-fl-price-list-fr.pdf"
_CLS_L = [("149", "Blanc polaire", "blanc", "U", "Sans supplément."), ("040", "Noir", "noir", "U", ""),
          ("197", "Noir obsidienne", "noir", "M", ""), ("831", "Gris graphite", "gris_anthracite", "M", ""),
          ("859", "Argent mojave", "argent", "M", ""), ("922", "Argent high-tech", "argent", "M", ""),
          ("970", "Bleu spectral", "bleu", "M", ""), ("992", "Gris sélénite", "gris", "M", ""),
          ("589", "Rouge jupiter", "rouge", "U", ""), ("124", "Gris classique MANUFAKTUR", "gris", "U", ""),
          ("032", "Bleu mystique MANUFAKTUR", "bleu_fonce", "M", ""), ("041", "Graphite MANUFAKTUR", "gris_anthracite", "M", ""),
          ("385", "Bleu clair Côte d'Azur MANUFAKTUR", "bleu_clair", "M", ""), ("773", "Gris Teide clair MANUFAKTUR", "gris_clair", "M", ""),
          ("989", "Vert émeraude", "vert_bouteille", "M", ""), ("996", "Rouge jacinthe MANUFAKTUR", "rouge_fonce", "M", ""),
          ("799", "Blanc diamant bright MANUFAKTUR", "blanc_nacre", "N", ""), ("297", "Gris sélénite magno MANUFAKTUR", "gris", "X", "Aussi avec l'édition limitée P97."),
          ("049", "Blanc cachemire magno MANUFAKTUR", "blanc", "X", "Aussi avec l'édition limitée P97.")]
COULEURS += [
    Couleur("Mercedes-Benz", code, nom, teinte, {**FIN, "N": "nacree"}[f], [Cible("CLS", "C257", "1")], _CLS, annees=(2021, None),
            remarques=" ".join(x for x in ("Tarif CLS Coupé (restylé) Mercedes-Benz Suisse au 17 mai 2022 (copie publiée par le "
                                            "concessionnaire Merbag) ; codes imprimés avec le suffixe « U » ; teintes aussi proposées sur le "
                                            "Mercedes-AMG CLS 53.", rem) if x),
            a_verifier=(["Catégorie (unie / métallisée / MANUFAKTUR) mal lisible dans la mise en page du tarif : à vérifier."]
                        if code in ("124", "032", "041", "385", "773") else []))
    for code, nom, teinte, f, rem in _CLS_L
]
