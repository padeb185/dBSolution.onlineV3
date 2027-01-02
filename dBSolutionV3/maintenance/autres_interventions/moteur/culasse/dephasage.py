"""
Systèmes de déphasage d'arbre à cames et de levée variable : catalogue par marque, diagnostic, remplacement, joints.

Informations générales d'atelier : les couples de serrage, les valeurs électriques et les pressions d'huile
dépendent du moteur et se prennent toujours dans la documentation du constructeur.
"""
import unicodedata
from decimal import Decimal

from django.db import models
from django.utils.translation import gettext_lazy as _


# ==================================================================
# TYPES DE SYSTÈMES
# ==================================================================
TYPES = {
    "PHASE": _("Déphasage (calage variable)"),
    "LEVEE": _("Levée variable"),
    "MIXTE": _("Déphasage et levée variable"),
}

ARBRES = {
    "ADM": _("Admission"),
    "ECH": _("Échappement"),
    "ADM_ECH": _("Admission et échappement"),
    "VAR": _("Selon le moteur"),
}


def _s(code, groupe, marques, nom, type_, arbres, moteurs, principe, points, joints=""):
    return {"code": code, "groupe": groupe, "marques": marques, "nom": nom, "type": type_, "arbres": arbres,
            "moteurs": moteurs, "principe": principe, "points": points, "joints": joints}


SYSTEMES = [
    # ---- Honda
    _s("HONDA_VTEC", "Honda / Acura", ("honda", "acura"), "VTEC", "LEVEE", "VAR", "B16, B18C, D16, H22, F20C…",
       _("Deux profils de came : à haut régime, une électrovanne envoie l'huile sous pression qui verrouille les culbuteurs "
         "sur la came à grande levée."),
       _("Grille de l'électrovanne colmatée, pressostat VTEC défectueux, niveau d'huile bas, axes de verrouillage "
         "collés. Codes fréquents : P1259, P2646, P2647."),
       _("Joint à grille filtrante entre l'électrovanne et la culasse, joint du corps d'électrovanne, joint torique "
         "du pressostat.")),
    _s("HONDA_IVTEC", "Honda / Acura", ("honda", "acura"), "i-VTEC (VTEC + VTC)", "MIXTE", "ADM", "K20, K24…",
       _("VTEC (levée) complété par un déphaseur hydraulique à palettes sur l'arbre d'admission (VTC)."),
       _("Claquement bref au démarrage à froid (déphaseur VTC), chaîne allongée, crépine VTC ou grille VTEC colmatée. "
         "Codes fréquents : P0011, P0341, P2646."),
       _("Joint à grille du VTEC, crépine et joint du circuit VTC, joint torique de l'électrovanne VTC, joint de "
         "couvre-culasse.")),
    _s("HONDA_TURBO", "Honda / Acura", ("honda", "acura"), "VTEC Turbo / double VTC", "MIXTE", "ADM_ECH", "L15B, K20C…",
       _("Déphaseurs sur les deux arbres ; levée variable à l'échappement sur certaines versions (K20C1)."),
       _("Qualité et dilution de l'huile, électrovannes encrassées, calage de la chaîne.")),
    # ---- BMW
    _s("BMW_VANOS", "BMW / Mini", ("bmw", "alpina"), "VANOS simple", "PHASE", "ADM", "M50TU, M52, S50 (US), S52…",
       _("Un piston hydraulique déplace un pignon à denture hélicoïdale et décale l'arbre d'admission."),
       _("Joint du piston aplati et durci : perte de couple à bas régime, consommation en hausse. Jeu du roulement : "
         "cliquetis vers 2 000 tr/min."),
       _("Kit de joints de piston (bague PTFE et joint torique en Viton), joint entre le VANOS et la culasse, rondelles "
         "du tuyau d'huile, joint de couvre-culasse.")),
    _s("BMW_DOUBLE_VANOS", "BMW / Mini", ("bmw", "alpina"), _("Double VANOS à pistons"), "PHASE", "ADM_ECH", "M52TU, M54, M56…",
       _("Deux pistons hydrauliques dans un même bloc : calage continu de l'admission et de l'échappement."),
       _("Joints des deux pistons durcis, à-coups au ralenti à froid (M52TU), électrovannes encrassées."),
       _("Kit de joints des deux pistons, petits joints toriques des chapeaux, joint du bloc VANOS, rondelles du "
         "tuyau d'huile.")),
    _s("BMW_VANOS_HP", "BMW / Mini", ("bmw", "alpina"), _("Double VANOS haute pression (BMW M)"), "PHASE", "ADM_ECH", "S50B32, S54, S62…",
       _("Pompe haute pression propre au VANOS ; pistons hydrauliques commandés par un bloc d'électrovannes."),
       _("Ergots du disque de pompe, vis de moyeu qui se desserrent, bloc d'électrovannes, joints de plaque."),
       _("Joints de pistons, joints toriques de la plaque, joints du bloc d'électrovannes, joint du bloc VANOS.")),
    _s("BMW_VANOS_PALETTES", "BMW / Mini", ("bmw", "alpina", "mini"), _("VANOS à palettes"), "PHASE", "ADM_ECH",
       "N42, N46, N52, N54, N55, N20, B38, B48, B58…",
       _("Un déphaseur à palettes en bout de chaque arbre, commandé par une électrovanne par arbre."),
       _("Électrovannes ou clapets anti-retour encrassés, vis de déphaseur desserrées ou cassées (rappels sur certains six "
         "cylindres), chaîne allongée."),
       _("Joints toriques des électrovannes, joint de couvre-culasse, joints de carter de distribution.")),
    _s("BMW_VALVETRONIC", "BMW / Mini", ("bmw", "alpina", "mini"), "Valvetronic", "LEVEE", "ADM", "N42, N46, N52, N55, N20, B48, B58…",
       _("Un moteur électrique fait tourner un arbre à excentriques : la levée d'admission varie en continu et remplace "
         "presque le papillon."),
       _("Servomoteur, capteur d'arbre à excentriques (huile dans le connecteur), usure de l'arbre et des leviers. "
         "Apprentissage des butées obligatoire après remplacement."),
       _("Joint du servomoteur, joint du capteur, joint de couvre-culasse.")),
    # ---- Porsche
    _s("PORSCHE_VARIOCAM", "Porsche", ("porsche",), "VarioCam", "PHASE", "ADM", _("968, premiers Boxster 986 et 911 (996)"),
       _("Le tendeur hydraulique placé entre les deux arbres déplace la chaîne et décale l'arbre d'admission."),
       _("Patins du tendeur usés, pignons creusés, électrovanne, chaîne entre arbres allongée. Contrôler l'écart de "
         "calage des arbres à la valise."),
       _("Joint du tendeur, joint d'électrovanne, joint demi-lune ou bouchons d'extrémité, pâte à joint sur le "
         "couvre-arbres.")),
    _s("PORSCHE_VARIOCAM_PLUS", "Porsche", ("porsche",), "VarioCam Plus", "MIXTE", "ADM", _("996 Turbo, 996 phase 2, 997, 987, Cayenne…"),
       _("Déphaseur à palettes sur l'admission et poussoirs commutables entre petite et grande levée."),
       _("Poussoirs qui ne commutent plus, électrovannes de levée et de calage, vis de déphaseur sur certains moteurs."),
       _("Joints des électrovannes, bouchons d'arbres à cames, pâte à joint du couvre-arbres.")),
    # ---- Groupe Volkswagen
    _s("VAG_TENDEUR", "Volkswagen / Audi / Seat / Škoda", ("volkswagen", "vw", "audi", "seat", "skoda"),
       _("Calage par tendeur de chaîne"), "PHASE", "ADM", "1.8 20V, 1.8 T, V6 2.4 / 2.8 30V…",
       _("Le tendeur hydraulique entre les deux arbres fait varier la longueur de chaîne et décale l'admission (N205)."),
       _("Patins du tendeur usés, bruit de chaîne, électrovanne N205. Compter les maillons entre les repères au remontage."),
       _("Joint de tendeur avec son joint demi-lune, joint de couvre-culasse, joints spi d'arbres.")),
    _s("VAG_PALETTES", "Volkswagen / Audi / Seat / Škoda", ("volkswagen", "vw", "audi", "seat", "cupra", "skoda", "bentley"),
       _("Variateur à palettes"), "PHASE", "VAR", "2.0 TFSI, 1.4 TSI, EA888, EA211, VR6 24V, V6 et V8 FSI…",
       _("Variateur hydraulique à palettes en bout d'arbre, commandé par l'électrovanne N205 (et N318 à l'échappement)."),
       _("Chaîne allongée et tendeur (EA888, EA111), grille de palier d'arbre colmatée, variateur bruyant à froid. Vis ou "
         "valve centrale à filetage à gauche sur certains moteurs."),
       _("Joint du carter supérieur, joint de l'électrovanne, joint du couvre-culasse ou pâte à joint.")),
    _s("VAG_VALVELIFT", "Volkswagen / Audi / Seat / Škoda", ("volkswagen", "audi", "seat", "cupra", "skoda", "porsche"), "Audi valvelift (AVS)",
       "LEVEE", "VAR", _("2.0 TFSI EA888 (échappement), V6 2.8 / 3.2 FSI (admission)"),
       _("Des doigts commandés électriquement font coulisser des manchons de came : deux profils de levée."),
       _("Actionneur ou doigt bloqué, manchon qui ne coulisse plus, code de position de levée."),
       _("Joint torique de chaque actionneur.")),
    # ---- Mercedes
    _s("MERCEDES_MAGNET", "Mercedes-Benz / Smart", ("mercedes", "mercedes-benz"), _("Calage d'admission à électro-aimant"), "PHASE", "ADM",
       "M104, M111, M119, M120…",
       _("Un électro-aimant en façade déplace un tiroir ; l'huile décale l'arbre d'admission en deux positions."),
       _("Électro-aimant qui fuit : l'huile remonte par le faisceau jusqu'au calculateur. Bruit de variateur à froid."),
       _("Joint de l'électro-aimant, joint du couvercle avant, joint de couvre-culasse.")),
    _s("MERCEDES_PALETTES", "Mercedes-Benz / Smart", ("mercedes", "mercedes-benz"), _("Variateurs à palettes"), "PHASE", "ADM_ECH",
       "M271, M272, M273, M274, M276, M278…",
       _("Un variateur à palettes par arbre, commandé par un électro-aimant en façade."),
       _("Dents des variateurs usées et chaîne allongée (M271), électro-aimants qui fuient, pignon d'arbre d'équilibrage "
         "(premiers M272) ou pignon intermédiaire (premiers M273) usés : décalage de calage sur les deux bancs."),
       _("Joints des électro-aimants, joints des couvercles avant, bouchons arrière de culasse.")),
    _s("MERCEDES_CAMTRONIC", "Mercedes-Benz / Smart", ("mercedes", "mercedes-benz"), "CAMTRONIC", "LEVEE", "ADM", _("certains M270 1.6 et moteurs suivants"),
       _("Manchons de came coulissants à deux levées d'admission."),
       _("Actionneur électromagnétique, manchon bloqué."), _("Joint de l'actionneur.")),
    # ---- Toyota / Lexus
    _s("TOYOTA_VVTI", "Toyota / Lexus", ("toyota", "lexus", "scion", "daihatsu", "lotus"), "VVT-i", "PHASE", "ADM", "2JZ-GE, 1NZ, 2AZ, 1ZZ…",
       _("Déphaseur à palettes sur l'admission, commandé par une électrovanne (OCV)."),
       _("Filtre ou électrovanne OCV encrassés, pignon VVT-i bruyant une à deux secondes au démarrage à froid. Codes "
         "fréquents : P0010, P0011, P0012, P0016."),
       _("Joint torique de l'électrovanne, joint du filtre OCV, joint de couvre-culasse.")),
    _s("TOYOTA_DUAL", "Toyota / Lexus", ("toyota", "lexus", "scion", "subaru"), _("Double VVT-i / VVT-iW"), "PHASE", "ADM_ECH", "2GR, 1ZR, 2ZR, 2AR, 8AR…",
       _("Déphaseur sur les deux arbres ; le VVT-iW élargit la plage à l'admission (cycle Atkinson)."),
       _("Pignon d'admission bruyant à froid, électrovannes, filtres, chaîne."),
       _("Joints toriques des électrovannes, joints de filtres, joints de couvre-culasse.")),
    _s("TOYOTA_VVTIE", "Toyota / Lexus", ("toyota", "lexus"), "VVT-iE", "PHASE", "ADM_ECH", _("V8 1UR-FSE et moteurs Dynamic Force"),
       _("L'admission est décalée par un moteur électrique, l'échappement reste hydraulique."),
       _("Moteur ou boîtier électronique de commande : contrôler l'alimentation et le réseau de bord avant le mécanisme."),
       _("Joint du moteur électrique.")),
    _s("TOYOTA_VVTLI", "Toyota / Lexus", ("toyota", "lotus"), "VVTL-i", "MIXTE", "VAR", "2ZZ-GE",
       _("VVT-i à l'admission et seconde came à grande levée à haut régime, sur les deux arbres."),
       _("Vis d'axe de culbuteurs cassée sur les premiers moteurs (perte de la grande levée), filtre et électrovanne de levée."),
       _("Joints des deux électrovannes, joint de couvre-culasse.")),
    _s("TOYOTA_VALVEMATIC", "Toyota / Lexus", ("toyota",), "Valvematic", "MIXTE", "ADM_ECH", "3ZR-FAE, 2ZR-FAE…",
       _("Levée d'admission continue par moteur électrique, avec double VVT-i."),
       _("Actionneur Valvematic et sa commande ; initialisation après remplacement."), _("Joint de l'actionneur.")),
    # ---- Nissan / Infiniti
    _s("NISSAN_CVTCS", "Nissan / Infiniti", ("nissan", "infiniti"), "NVCS / CVTCS", "PHASE", "VAR", "SR20, QR25, MR20, VQ35…",
       _("Calage à deux positions (NVCS) puis continu (CVTCS) ; électromagnétique à l'échappement sur certains VQ35."),
       _("Chaîne allongée (QR, MR), électrovanne, joints de galerie d'huile du carter avant (VQ35) : pression trop faible au "
         "déphaseur."),
       _("Joint d'électrovanne, joints de galerie d'huile, joints des couvercles de déphaseur.")),
    _s("NISSAN_VVL", "Nissan / Infiniti", ("nissan",), "Neo VVL", "LEVEE", "ADM_ECH", "SR16VE, SR20VE…",
       _("Deux profils de came sélectionnés par pression d'huile, séparément à l'admission et à l'échappement."),
       _("Électrovannes de levée, pression d'huile."), _("Joints des électrovannes.")),
    _s("NISSAN_VVEL", "Nissan / Infiniti", ("nissan", "infiniti"), "VVEL", "MIXTE", "ADM", "VQ37VHR, VK50VE, VK56VD…",
       _("Levée d'admission continue par moteur électrique et arbre de commande, avec CVTCS."),
       _("Actionneur et capteur de position ; certains éléments ne se vendent qu'avec la culasse."), _("Joint de l'actionneur.")),
    # ---- Autres japonaises
    _s("MITSUBISHI_MIVEC", "Mitsubishi", ("mitsubishi",), "MIVEC", "MIXTE", "VAR", "4G92, 4G69, 4B11, 4B12…",
       _("Selon le moteur : changement de came par pression d'huile (anciens) ou déphaseurs à palettes (série 4B)."),
       _("Filtre et électrovanne, chaîne (4B), pignons MIVEC bruyants à froid."), _("Joint d'électrovanne, joint de couvre-culasse.")),
    _s("MAZDA_SVT", "Mazda", ("mazda",), "S-VT", "PHASE", "VAR", "BP-VE, MZR 1.8 / 2.0 / 2.3, Skyactiv-G…",
       _("Déphaseur hydraulique à l'admission ; double S-VT, avec admission électrique, sur les Skyactiv-G."),
       _("Bruit de déphaseur et chaîne allongée sur 2.3 DISI turbo, électrovanne encrassée."),
       _("Joint d'électrovanne, joint de couvre-culasse.")),
    _s("SUBARU_AVCS", "Subaru", ("subaru",), "AVCS / double AVCS", "PHASE", "VAR", "EJ20, EJ25 turbo, EZ30, FB20, FA20…",
       _("Un déphaseur à palettes par arbre concerné, sur chaque culasse."),
       _("Petits filtres des vis banjo colmatés (moteurs EJ), électrovannes, huile sale. Comparer les deux bancs."),
       _("Rondelles des vis banjo, joints d'électrovannes, joints de couvre-culasse.")),
    _s("SUBARU_AVLS", "Subaru", ("subaru",), "i-AVLS", "LEVEE", "ADM", "EJ253, EZ30R…",
       _("Changement de profil d'une partie des soupapes d'admission par pression d'huile."),
       _("Pressostat, électrovanne, niveau d'huile."), _("Joints d'électrovanne et de pressostat.")),
    _s("SUZUKI_VVT", "Suzuki", ("suzuki",), "VVT", "PHASE", "ADM", "M13A, M15A, M16A, K12…",
       _("Déphaseur à palettes sur l'admission."), _("Électrovanne et filtre encrassés, chaîne allongée."),
       _("Joint d'électrovanne, joint de couvre-culasse.")),
    # ---- Hyundai / Kia
    _s("HYUNDAI_CVVT", "Hyundai / Kia / Genesis", ("hyundai", "kia", "genesis"), "CVVT / D-CVVT", "PHASE", "VAR", "Gamma, Kappa, Theta II, Lambda…",
       _("Déphaseur à palettes à l'admission (CVVT) ou sur les deux arbres (D-CVVT), électrique sur certaines versions."),
       _("Filtre OCV, électrovanne, chaîne allongée, niveau d'huile."), _("Joint d'électrovanne, joint du filtre OCV, joint de couvre-culasse.")),
    _s("HYUNDAI_CVVD", "Hyundai / Kia / Genesis", ("hyundai", "kia"), "CVVD", "MIXTE", "ADM", "Smartstream 1.6 T-GDi…",
       _("Un moteur électrique excentre les cames : la durée d'ouverture d'admission varie en continu."),
       _("Actionneur et apprentissage à la valise après remplacement."), _("Joint de l'actionneur.")),
    # ---- Ford
    _s("FORD_VCT", "Ford", ("ford", "lincoln", "mercury"), "VCT / Ti-VCT", "PHASE", "VAR", "1.7 Zetec-S, 1.6 Ti-VCT, EcoBoost, 5.4 Triton, 3.5 V6, 5.0 V8…",
       _("Déphaseurs à palettes, à l'admission, à l'échappement ou sur les deux arbres (Ti-VCT)."),
       _("Claquement à chaud au ralenti (5.4 Triton) ou à froid (3.5 EcoBoost), électrovannes, pression d'huile, courroie de "
         "distribution (1.6 Ti-VCT)."),
       _("Joints des électrovannes, joints spi d'arbres, joint de couvre-culasse, joint de carter de distribution.")),
    # ---- General Motors / Opel
    _s("OPEL_VVT", "Opel / Vauxhall / Chevrolet / GM", ("opel", "vauxhall", "chevrolet", "saab", "cadillac", "buick", "gmc", "holden"),
       _("VVT / DCVCP"), "PHASE", "ADM_ECH", "Z16XER, Z18XER, A14XER, Ecotec, V6 High Feature…",
       _("Un déphaseur à palettes par arbre, entraîné par courroie ou par chaîne, avec une électrovanne par arbre."),
       _("Grilles d'électrovannes colmatées ou déchirées (1.6 et 1.8 XER), poulies bruyantes à froid, chaîne allongée (V6)."),
       _("Joints toriques des électrovannes, bouchon de poulie, joints spi d'arbres, joint de couvre-culasse.")),
    _s("GM_V8_VVT", "Opel / Vauxhall / Chevrolet / GM", ("chevrolet", "gmc", "cadillac", "holden"), _("VVT à arbre central"), "PHASE", "ADM_ECH",
       _("V8 5.3, 6.0, 6.2 Gen IV et V"),
       _("Un seul déphaseur sur l'arbre à cames central : admission et échappement bougent ensemble."),
       _("Aimant de commande, vis-valve centrale, chaîne."), _("Joint du carter avant, joint de l'aimant.")),
    # ---- Fiat / Alfa / Lancia
    _s("FIAT_VARIATEUR", "Fiat / Alfa Romeo / Lancia", ("fiat", "alfa romeo", "alfa-romeo", "lancia", "abarth"), _("Variateur de phase"), "PHASE", "ADM",
       "Twin Spark 1.6 / 1.8 / 2.0, 1.8 16V, JTS…",
       _("Un piston hydraulique à denture hélicoïdale décale l'arbre d'admission en deux positions."),
       _("Bruit de moteur diesel pendant quelques secondes au démarrage. Se remplace avec la courroie de distribution ; "
         "outils de calage des arbres obligatoires."),
       _("Joint spi d'arbre, joint de l'électro-aimant, joint de couvre-culasse.")),
    _s("FIAT_MULTIAIR", "Fiat / Alfa Romeo / Lancia", ("fiat", "alfa romeo", "alfa-romeo", "lancia", "abarth", "jeep", "dodge"), "MultiAir / TwinAir", "MIXTE", "ADM",
       "1.4 MultiAir, 0.9 TwinAir, 2.4 Tigershark…",
       _("Une seule came : l'huile transmet le mouvement aux soupapes d'admission, une électrovanne par cylindre règle "
         "l'ouverture et la levée."),
       _("Filtre à huile du module colmaté, électrovanne d'un cylindre, huile non conforme : ratés sur un cylindre à froid. Le "
         "module se remplace complet."),
       _("Filtre et joint du module, joint de couvre-culasse.")),
    # ---- Renault / Dacia
    _s("RENAULT_DEPHASEUR", "Renault / Dacia", ("renault", "dacia"), _("Déphaseur d'admission"), "PHASE", "ADM", "K4M, F4R, F4Rt, F5R…",
       _("Poulie déphaseuse sur l'arbre d'admission, commandée par une électrovanne."),
       _("Bruit de claquement ou de moteur diesel au ralenti, ralenti instable, fuite par le bouchon. Se remplace avec la "
         "courroie ; poulies non clavetées : outils de calage obligatoires."),
       _("Bouchon et joint du déphaseur, joint spi d'arbre, joint d'électrovanne.")),
    _s("RENAULT_VVT", "Renault / Dacia", ("renault", "dacia"), _("VVT à palettes"), "PHASE", "VAR", "H4Bt, H5Ft, H4M, M5Mt…",
       _("Déphaseurs à palettes sur moteur à chaîne."),
       _("Chaîne allongée (1.2 TCe H5Ft), électrovanne, niveau d'huile bas."), _("Joint d'électrovanne, pâte à joint du carter.")),
    # ---- PSA / Mini
    _s("PSA_VTI", "Peugeot / Citroën / DS / Mini", ("peugeot", "citroen", "ds", "mini"), "VTi (VVT + Valvetronic)", "MIXTE", "ADM_ECH", "EP3, EP6 (1.4 et 1.6 VTi)",
       _("Deux déphaseurs à palettes et levée d'admission variable par moteur électrique."),
       _("Chaîne et tendeur, électrovannes, moteur de levée et arbre intermédiaire, consommation d'huile."),
       _("Joints d'électrovannes, joint du moteur de levée, joint de couvre-culasse.")),
    _s("PSA_VVT", "Peugeot / Citroën / DS / Mini", ("peugeot", "citroen", "ds", "mini"), "VVT (THP, PureTech, EW10A)", "PHASE", "VAR", "EP6DT / CDT, EB2, EW10A…",
       _("Déphaseur à palettes à l'admission (THP, EW10A) ou sur les deux arbres (PureTech)."),
       _("THP : chaîne allongée, tendeur, électrovanne. PureTech à courroie humide : débris de courroie dans la crépine et "
         "les grilles, à contrôler avant de remplacer un déphaseur."),
       _("Joints d'électrovannes, joint de couvre-culasse, joints spi d'arbres (EW10A).")),
    # ---- Volvo
    _s("VOLVO_CVVT", "Volvo", ("volvo", "polestar"), "CVVT / VVT", "PHASE", "VAR", "B5244, B5254, B4204…",
       _("Déphaseur à palettes sur un ou deux arbres, entraîné par courroie."),
       _("Fuite du moyeu ou du joint spi sur la courroie, électrovanne et son joint à grille, huile trop vieille."),
       _("Joint à grille de l'électrovanne, joints spi d'arbres, pâte à joint du couvre-arbres.")),
    # ---- Jaguar / Land Rover / MG Rover
    _s("JLR_VVT", "Jaguar / Land Rover", ("jaguar", "land rover", "land-rover", "range rover"), "VVT / VCT", "PHASE", "VAR", "AJ26, AJ27, AJ34, AJ133, Si4…",
       _("Calage d'admission à deux positions (AJ26) puis continu ; sur les deux arbres pour les V8 récents."),
       _("Tendeurs de chaînes, électrovannes, filtres (AJ27)."), _("Joints d'électrovannes, joints de couvre-culasse.")),
    _s("JLR_CVVL", "Jaguar / Land Rover", ("jaguar", "land rover", "land-rover", "range rover"), _("CVVL électrohydraulique"), "MIXTE", "ADM", _("Ingenium essence"),
       _("Levée d'admission commandée par l'huile et une électrovanne par cylindre, comme le MultiAir."),
       _("Huile conforme obligatoire, module et filtre."), _("Joints du module et de couvre-culasse.")),
    _s("ROVER_VVC", "MG / Rover", ("mg", "rover", "lotus"), "VVC", "MIXTE", "ADM", _("1.8 K VVC"),
       _("Des mécanismes à excentrique font varier la durée d'ouverture d'admission."),
       _("Unité de commande hydraulique, courroie arrière, réglage du mécanisme."), _("Joints de l'unité hydraulique, joints spi d'arbres.")),
    # ---- Chrysler
    _s("CHRYSLER_VVT", "Chrysler / Dodge / Jeep / Ram", ("chrysler", "dodge", "jeep", "ram"), "VVT", "PHASE", "VAR", "3.6 Pentastar, 5.7 HEMI, 2.4 World Engine…",
       _("Quatre déphaseurs sur le 3.6 ; un seul sur l'arbre central du 5.7 HEMI."),
       _("Électrovannes, culbuteurs à rouleaux (3.6), filtres des vis-valves."), _("Joints des électrovannes et de couvre-culasse.")),
    # ---- Italiennes sportives
    _s("FERRARI_VARIATEUR", "Ferrari / Maserati / Lamborghini", ("ferrari", "maserati", "lamborghini"), _("Variateurs hydrauliques"), "PHASE", "VAR",
       _("Ferrari 360, F430, 458 ; Maserati V8 ; Lamborghini V10 et V12"),
       _("Variateurs commandés par l'huile du moteur ou par une pompe haute pression propre."),
       _("Variateurs à remplacer selon l'indice (Maserati et Ferrari V8), fuites, pompe haute pression. Calage au comparateur "
         "ou aux outils d'usine."), _("Joints des variateurs, joints de façade, joints spi d'arbres.")),
    # ---- Autres
    _s("AUTRE", _("Autres marques"), (), _("Autre système (à préciser en remarque)"), "PHASE", "VAR", "",
       _("La plupart des systèmes utilisent un déphaseur à palettes alimenté par l'huile moteur et une électrovanne."),
       _("Suivre le diagnostic général ci-dessous."), _("Joint d'électrovanne, joint de couvre-culasse, joints spi d'arbres.")),
]

PAR_CODE = {s["code"]: s for s in SYSTEMES}


def _groupes():
    groupes = []
    for s in SYSTEMES:
        if not groupes or groupes[-1][0] != s["groupe"]:
            groupes.append((s["groupe"], []))
        groupes[-1][1].append(s)
    return groupes


SYSTEME_CHOICES = [("AUCUN", _("Aucun système variable"))] + [
    (g, [(s["code"], s["nom"]) for s in liste]) for g, liste in _groupes()]


def normaliser(nom):
    nom = unicodedata.normalize("NFKD", str(nom or "")).encode("ascii", "ignore").decode().lower().strip()
    return " ".join(nom.split())


def systemes_de_la_marque(marque):
    """Systèmes connus pour une marque (nom tel qu'enregistré sur le véhicule)."""
    m = normaliser(marque)
    return [s for s in SYSTEMES if m and m in s["marques"]]


def marque_du_vehicule(exemplaire):
    for source in (exemplaire, getattr(exemplaire, "voiture_modele", None)):
        marque = getattr(source, "voiture_marque", None)
        if marque is not None:
            return getattr(marque, "nom_marque", "") or ""
    return ""


def choix_pour_marque(marque):
    """Liste déroulante : systèmes de la marque du véhicule d'abord, puis tous les autres groupes."""
    propres = systemes_de_la_marque(marque)
    tete = [("", _("Non renseigné")), ("AUCUN", _("Aucun système variable"))]
    if not propres:
        return tete + SYSTEME_CHOICES[1:]
    codes = {s["code"] for s in propres}
    autres = []
    for g, liste in _groupes():
        reste = [(s["code"], s["nom"]) for s in liste if s["code"] not in codes]
        if reste:
            autres.append((g, reste))
    return tete + [(_("Marque du véhicule"), [(s["code"], s["nom"]) for s in propres])] + autres


def groupes_affichage(marque=""):
    """Catalogue pour la page guide : [(groupe, [système + libellés])], limité à une marque si elle est connue."""
    propres = {s["code"] for s in systemes_de_la_marque(marque)}
    resultat = []
    for g, liste in _groupes():
        lignes = [dict(s, type_label=TYPES[s["type"]], arbres_label=ARBRES[s["arbres"]])
                  for s in liste if not propres or s["code"] in propres]
        if lignes:
            resultat.append((g, lignes))
    return resultat


# ==================================================================
# DIAGNOSTIC
# ==================================================================
SYMPTOMES = [
    ("BRUIT_FROID", _("Claquement bref au démarrage à froid")),
    ("BRUIT_CHAUD", _("Claquement au ralenti à chaud")),
    ("RALENTI", _("Ralenti instable ou calage")),
    ("PERTE_COUPLE", _("Manque de couple à bas régime")),
    ("PERTE_HAUT", _("Manque de puissance à haut régime")),
    ("CONSOMMATION", _("Consommation de carburant en hausse")),
    ("DEMARRAGE", _("Démarrage difficile")),
    ("VOYANT", _("Voyant moteur allumé")),
    ("FUITE", _("Fuite d'huile en façade ou à l'électrovanne")),
]


class TestActif(models.TextChoices):
    NON_FAIT = "NON_FAIT", _("Non fait")
    OK = "OK", _("L'angle suit la commande")
    LENT = "LENT", _("L'angle suit avec retard")
    AUCUN = "AUCUN", _("Aucune réaction")
    BLOQUE = "BLOQUE", _("Ne revient pas à la position de repos")


class EtatGrille(models.TextChoices):
    NON_CONTROLE = "NON_CONTROLE", _("Non contrôlée")
    PROPRE = "PROPRE", _("Propre")
    ENCRASSEE = "ENCRASSEE", _("Encrassée")
    DECHIREE = "DECHIREE", _("Déchirée ou absente")


class EtatCalage(models.TextChoices):
    NON_CONTROLE = "NON_CONTROLE", _("Non contrôlé")
    OK = "OK", _("Conforme")
    DECALE = "DECALE", _("Décalé")


class EtatHuile(models.TextChoices):
    NON_CONTROLE = "NON_CONTROLE", _("Non contrôlée")
    OK = "OK", _("Niveau et qualité corrects")
    BAS = "BAS", _("Niveau trop bas")
    SALE = "SALE", _("Sale ou trop ancienne")
    VISCOSITE = "VISCOSITE", _("Viscosité ou norme incorrecte")


CODES_OBD = [
    ("P0010 / P0020", _("Circuit de l'électrovanne d'admission, banc 1 / banc 2")),
    ("P0013 / P0023", _("Circuit de l'électrovanne d'échappement, banc 1 / banc 2")),
    ("P0011 / P0021", _("Admission trop avancée ou système hors tolérance, banc 1 / banc 2")),
    ("P0012 / P0022", _("Admission trop retardée, banc 1 / banc 2")),
    ("P0014 / P0024", _("Échappement trop avancé, banc 1 / banc 2")),
    ("P0015 / P0025", _("Échappement trop retardé, banc 1 / banc 2")),
    ("P0016 à P0019", _("Corrélation vilebrequin / arbre à cames : vérifier d'abord la distribution")),
    ("P0340 à P0349", _("Circuit des capteurs d'arbre à cames")),
    ("P2646 / P2647", _("Commande de culbuteurs variable (VTEC et systèmes comparables)")),
]
CODES_CIRCUIT = ("P0010", "P0020", "P0013", "P0023")
CODES_CORRELATION = ("P0016", "P0017", "P0018", "P0019")
CODES_CAPTEUR = tuple(f"P{n:04d}" for n in range(340, 350))
CODES_LEVEE = ("P1259", "P2646", "P2647", "P2648", "P2649")

ETAPES_DIAGNOSTIC = [
    _("Lire les codes et les données figées, puis noter la consigne et l'angle mesuré de chaque arbre."),
    _("Contrôler le niveau, l'état, la viscosité et la norme de l'huile : c'est la première cause de panne."),
    _("Contrôler le connecteur, le faisceau et la résistance de l'électrovanne, et la comparer à la valeur du constructeur."),
    _("Commander l'électrovanne à la valise, moteur chaud : l'angle doit suivre puis revenir au repos."),
    _("Déposer l'électrovanne : contrôler la grille, le tiroir et les joints."),
    _("Sur un moteur en V ou à plat, permuter les électrovannes entre les bancs si elles sont identiques : si le défaut "
      "suit, l'électrovanne est en cause."),
    _("Mesurer la pression d'huile à chaud au manomètre si le défaut persiste."),
    _("Avec un code de corrélation, vérifier le calage et l'allongement de la chaîne avant de remplacer le déphaseur."),
    _("Ne conclure au déphaseur qu'après ces contrôles : jeu au verrouillage, fuite interne ou bruit localisé."),
]

ETAPES_REMPLACEMENT = [
    _("Débrancher la batterie, laisser refroidir le moteur et relever les repères de distribution."),
    _("Amener le moteur au point de calage et poser les outils de pigeage du vilebrequin et des arbres à cames."),
    _("Maintenir l'arbre par son méplat ou avec l'outil prévu pour desserrer la vis centrale : jamais sur les piges. Vérifier le "
      "sens du filetage."),
    _("Repérer la position de repos verrouillée du déphaseur neuf ; ne pas le démonter."),
    _("Nettoyer les portées et les canaux d'huile, puis huiler les paliers et le moyeu."),
    _("Monter une vis neuve si le constructeur l'exige et serrer au couple et à l'angle de sa documentation."),
    _("Remplacer les joints déposés, l'électrovanne si sa grille est abîmée, et la chaîne ou la courroie si leur état l'impose."),
    _("Déposer les piges, faire deux tours de vilebrequin à la main et recontrôler le calage."),
    _("Remplacer l'huile et le filtre, effacer les codes, faire les apprentissages demandés et contrôler les angles à chaud."),
]

JOINTS = [
    (_("Joint ou grille de l'électrovanne"), _("À chaque dépose. Une grille déchirée peut envoyer des débris dans le déphaseur.")),
    (_("Joints internes du déphaseur"), _("Seulement sur les systèmes à piston réparables (VANOS) ; un déphaseur à palettes se "
                                         "remplace complet.")),
    (_("Joint de couvre-culasse"), _("À chaque dépose, avec les rondelles des vis et les joints de puits de bougies.")),
    (_("Joint spi d'arbre à cames"), _("À chaque dépose de poulie, surtout si la distribution est à courroie.")),
    (_("Joint de carter, de tendeur ou demi-lune"), _("Selon le moteur ; respecter le temps de prise de la pâte à joint.")),
    (_("Rondelles et joints toriques de tuyau d'huile"), _("Toujours neufs.")),
]


def _codes(texte):
    texte = (texte or "").upper().replace(";", " ").replace(",", " ").replace("/", " ")
    return texte.split()


def analyser(c):
    """Pistes de diagnostic, de la plus probable à vérifier en premier : [(niveau, texte)] ; niveau alerte | info | ok."""
    pistes = []
    codes = _codes(c.diag_codes_defaut)
    a = lambda liste: any(x in liste for x in codes)
    huile_mauvaise = c.diag_huile in (EtatHuile.BAS, EtatHuile.SALE, EtatHuile.VISCOSITE)

    if huile_mauvaise:
        pistes.append(("alerte", _("Corriger d'abord l'huile (niveau, vidange, norme), puis refaire le test : un déphaseur "
                                   "mal alimenté donne les mêmes symptômes qu'un déphaseur usé.")))
    if c.diag_resistance_electrovanne is not None:
        r = Decimal(c.diag_resistance_electrovanne)
        if r < 1:
            pistes.append(("alerte", _("Résistance presque nulle : électrovanne en court-circuit.")))
        elif r > 100:
            pistes.append(("alerte", _("Résistance très élevée : bobine coupée ou mauvais contact.")))
        else:
            pistes.append(("info", _("Résistance mesurée : à comparer à la valeur du constructeur (souvent entre 5 et 15 Ω à "
                                     "20 °C).")))
    if a(CODES_CIRCUIT):
        pistes.append(("alerte", _("Code de circuit : contrôler le connecteur, le faisceau et l'électrovanne avant la mécanique.")))
    if a(CODES_CAPTEUR):
        pistes.append(("alerte", _("Code de capteur d'arbre à cames : contrôler le capteur, sa cible et son câblage.")))
    if c.diag_grille == EtatGrille.ENCRASSEE:
        pistes.append(("alerte", _("Grille encrassée : nettoyer ou remplacer l'électrovanne et son joint, puis vidanger.")))
    elif c.diag_grille == EtatGrille.DECHIREE:
        pistes.append(("alerte", _("Grille déchirée : remplacer l'électrovanne et rechercher les débris dans les canaux et le "
                                   "déphaseur.")))
    if c.diag_calage == EtatCalage.DECALE or a(CODES_CORRELATION):
        pistes.append(("alerte", _("Calage ou corrélation en défaut : vérifier la chaîne ou la courroie, le tendeur et les repères "
                                   "avant de remplacer le déphaseur. Éviter de faire tourner le moteur si le décalage est confirmé.")))
    if a(CODES_LEVEE):
        pistes.append(("alerte", _("Code de levée variable : niveau d'huile, grille de l'électrovanne et pressostat d'abord.")))

    ecarts = []
    for nom, consigne, mesure in ((_("admission"), c.diag_angle_admission_consigne, c.diag_angle_admission_mesure),
                                  (_("échappement"), c.diag_angle_echappement_consigne, c.diag_angle_echappement_mesure)):
        if consigne is not None and mesure is not None:
            ecart = abs(Decimal(consigne) - Decimal(mesure))
            ecarts.append(ecart)
            if ecart > 5:
                pistes.append(("alerte", _("Écart de %(e)s° à l'%(a)s entre la consigne et la mesure : à comparer à la tolérance du "
                                           "constructeur.") % {"e": str(ecart).replace(".", ","), "a": nom}))

    autre_cause = any(n == "alerte" for n, _t in pistes if _t) and (
        huile_mauvaise or c.diag_grille in (EtatGrille.ENCRASSEE, EtatGrille.DECHIREE)
        or c.diag_calage == EtatCalage.DECALE or a(CODES_CIRCUIT + CODES_CORRELATION + CODES_CAPTEUR))
    if c.diag_test_actif in (TestActif.LENT, TestActif.AUCUN, TestActif.BLOQUE):
        if autre_cause:
            pistes.append(("info", _("Le déphaseur ne suit pas la commande : refaire le test après avoir corrigé les points "
                                     "ci-dessus.")))
        elif c.diag_grille == EtatGrille.PROPRE and c.diag_huile == EtatHuile.OK and c.diag_calage == EtatCalage.OK:
            pistes.append(("alerte", _("Huile, grille et calage corrects mais angle en défaut : mesurer la pression d'huile à chaud ; "
                                       "si elle est bonne, le déphaseur est probablement usé ou bloqué.")))
        else:
            pistes.append(("info", _("Angle en défaut : contrôler l'huile, la grille de l'électrovanne et le calage avant de "
                                     "conclure.")))
    symptomes = c.diag_symptomes or []
    if "BRUIT_FROID" in symptomes:
        pistes.append(("info", _("Claquement bref à froid : verrouillage du déphaseur, tendeur ou chaîne. Localiser le bruit au "
                                 "stéthoscope au premier démarrage.")))
    if "BRUIT_CHAUD" in symptomes:
        pistes.append(("info", _("Claquement à chaud : mesurer la pression d'huile au ralenti avant d'accuser le déphaseur.")))
    if "FUITE" in symptomes:
        pistes.append(("info", _("Fuite : contrôler les joints d'électrovanne et les connecteurs (huile dans le faisceau), puis les "
                                 "joints spi.")))
    if not pistes and c.diag_test_actif == TestActif.OK:
        pistes.append(("ok", _("L'angle suit la commande et aucun défaut n'est saisi : système en ordre.")))
    return pistes


def diagnostic_saisi(c):
    """Vrai si au moins un contrôle du système de déphasage est renseigné."""
    return bool(
        c.diag_symptomes or c.diag_codes_defaut or c.diag_test_actif != TestActif.NON_FAIT
        or c.diag_grille != EtatGrille.NON_CONTROLE or c.diag_calage != EtatCalage.NON_CONTROLE
        or c.diag_huile != EtatHuile.NON_CONTROLE
        or any(getattr(c, n) is not None for n in (
            "diag_angle_admission_consigne", "diag_angle_admission_mesure", "diag_angle_echappement_consigne",
            "diag_angle_echappement_mesure", "diag_resistance_electrovanne", "diag_pression_huile")))
