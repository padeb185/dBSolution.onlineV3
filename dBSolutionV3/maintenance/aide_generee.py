# -*- coding: utf-8 -*-
"""Aide des pages Maintenance (bouton « ? » ; voir core/aide.py).

Les modules d'intervention suivent tous le même schéma (historique, saisie, modification, fiche, suppression) :
l'aide est construite à partir du nom de l'intervention. Fichier généré, puis complété à la main en bas."""
from django.utils.text import format_lazy
from django.utils.translation import gettext_lazy as _

def LISTE(l):
    return {"but": format_lazy(_("Historique des interventions « {label} » du véhicule."), label=l),
            "etapes": [_("Cliquez sur une intervention pour son détail, sa modification ou son PDF."),
                       _("Le bouton d'ajout enregistre une nouvelle intervention pour ce véhicule.")]}

def SAISIE(l):
    return {"but": format_lazy(_("Saisie d'une intervention « {label} » sur le véhicule."), label=l),
            "etapes": [_("Indiquez la date et le kilométrage ; si l'écart avec le dernier relevé dépasse 2 000 km, une confirmation est demandée."),
                       _("Complétez les contrôles et mesures, les pièces remplacées et les remarques."),
                       _("Ajoutez le temps de main-d'œuvre des techniciens, puis enregistrez : l'intervention rejoint l'historique et le coût du véhicule.")]}

def MODIF(l):
    return {"but": format_lazy(_("Modification d'une intervention « {label} » déjà enregistrée."), label=l),
            "etapes": [_("Corrigez les valeurs erronées (mesures, pièces, temps de main-d'œuvre), puis enregistrez.")]}

def FICHE(l):
    return {"but": format_lazy(_("Fiche d'une intervention « {label} » : date, kilométrage, contrôles, pièces, main-d'œuvre et remarques."), label=l),
            "etapes": [_("Modifiez l'intervention, téléchargez son PDF ou supprimez-la avec les boutons de la page.")]}

def SUPPR(l):
    return {"but": format_lazy(_("Suppression d'une intervention « {label} »."), label=l),
            "etapes": [_("La page indique ce qui sera supprimé avec elle ; confirmez ou annulez.")]}

def TDB(l):
    return {"but": format_lazy(_("Tableau de bord « {label} » du véhicule : interventions disponibles et dernières réalisées."), label=l),
            "etapes": [_("Choisissez l'intervention à réaliser, ou ouvrez son historique.")]}

L0 = _("Esthétique")
L1 = _("Décontamination de la carrosserie")
L2 = _("Traitement céramique")
L3 = _("Nettoyage extérieur")
L4 = _("Polish")
L5 = _("Cire")
L6 = _("Contrôle complet")
L7 = _("Silent-blocs")
L8 = _("Essuie-glaces")
L9 = _("Checkup piste")
L10 = _("Nettoyage intérieur")
L11 = _("Boîtes de vitesses")
L12 = _("Électricité")
L13 = _("Géométrie")
L14 = _("Aides à la conduite")
L15 = _("Transmission")
L16 = _("Système AdBlue")
L17 = _("Accident")
L18 = _("Préparation course")
L19 = _("Préparation moteur course")
L20 = _("Arceau de sécurité")
L21 = _("Extincteur")
L22 = _("Sièges baquets et harnais")
L23 = _("Échappement course")
L24 = _("Boîtier électronique compétition")
L25 = _("Démontage pour la course")
L26 = _("Air jack")
L27 = _("Câblage course")
L28 = _("Climatisation")
L29 = _("ESP")
L30 = _("Équipements de sécurité")
L31 = _("Moteur")
L32 = _("Chaîne de distribution")
L33 = _("Alternateur")
L34 = _("Culasse")
L35 = _("Casse moteur")
L36 = _("Turbo")
L37 = _("Rodage")
L38 = _("Remplacement du moteur")
L39 = _("Admission")
L40 = _("Courroie de distribution")
L41 = _("Injection")
L42 = _("Allumage")
L43 = _("Bas moteur")
L44 = _("Métrologie moteur")
L45 = _("Lubrification")
L46 = _("Usinage moteur")
L47 = _("Bougies")
L48 = _("Bougies d'allumage")
L49 = _("Bougies de préchauffage")
L50 = _("Montage d'un turbo")
L51 = _("Électronique moteur")
L52 = _("Diagnostic AdBlue")
L53 = _("Tuyaux AdBlue")
L54 = _("Réservoir AdBlue")
L55 = _("Pompe AdBlue")
L56 = _("Ajout d'AdBlue")
L57 = _("Géométrie course")
L58 = _("Refroidissement")
L59 = _("Échappement")
L60 = _("Injecteur AdBlue")
L61 = _("Tuyaux du FAP")
L62 = _("Sonde FAP aval")
L63 = _("Silencieux")
L64 = _("Filtre à particules")
L65 = _("Collecteur d'échappement")
L66 = _("Régénération du FAP")
L67 = _("Valves d'échappement")
L68 = _("Sonde FAP amont")
L69 = _("Silent-blocs d'échappement")
L70 = _("Sonde lambda aval")
L71 = _("Catalyseur")
L72 = _("Pot DeNOx (SCR)")
L73 = _("Sonde lambda amont")
L74 = _("Capteur de pression du FAP")
L75 = _("Roulements de roue")
L76 = _("Banc de puissance")
L77 = _("Batterie")
L78 = _("Boîtier électronique")
L79 = _("Embrayage")
L80 = _("Boîte de transfert")
L81 = _("Aide au stationnement")
L82 = _("Boîte de vitesses")
L83 = _("Casse de boîte de vitesses")
L84 = _("Courroie d'accessoires")
L85 = _("ABS")
L86 = _("Arbre de transmission")
L87 = _("Cardans")
L88 = _("Fusibles")
L89 = _("Démarreur")
L90 = _("Boîte automatique")
L91 = _("Remplacement de la boîte automatique")
L92 = _("Suspension")
L93 = _("Suspension sport")
L94 = _("Suspension d'origine")
L95 = _("Vitrage")
L96 = _("Ventilation")
L97 = _("Niveaux")
L98 = _("Freins")
L99 = _("Contrôle des jeux")
L100 = _("Éclairage")
L101 = _("Pneus")
L102 = _("Crevaison")
L103 = _("Système de freinage")
L104 = _("Freins à tambour")
L105 = _("Frein à main")
L106 = _("Rénovation des mâchoires")
L107 = _("Frein à main hydraulique")
L108 = _("Nettoyage des freins")
L109 = _("Carrosserie (atelier)")
L110 = _("Entretien")

AIDE = {
    "esthetique:dashboard_esthetique": TDB(L0),
    "decontamination:decontamination_list": LISTE(L1),
    "decontamination:decontamination_form": SAISIE(L1),
    "decontamination:modifier_decontamination": MODIF(L1),
    "decontamination:decontamination_detail": FICHE(L1),
    "decontamination:delete_decontamination": SUPPR(L1),
    "ceramique:ceramique_list": LISTE(L2),
    "ceramique:ceramique_form": SAISIE(L2),
    "ceramique:modifier_ceramique": MODIF(L2),
    "ceramique:ceramique_detail": FICHE(L2),
    "ceramique:delete_ceramique": SUPPR(L2),
    "nettoyage_exterieur:nettoyage_ext_list": LISTE(L3),
    "nettoyage_exterieur:nettoyage_exterieur_view": SAISIE(L3),
    "nettoyage_exterieur:modifier_nettoyage_ext": MODIF(L3),
    "nettoyage_exterieur:nettoyage_ext_detail": FICHE(L3),
    "nettoyage_exterieur:delete_nettoyage_ext": SUPPR(L3),
    "polish:polish_list": LISTE(L4),
    "polish:polish_form": SAISIE(L4),
    "polish:modifier_polish": MODIF(L4),
    "polish:polish_detail": FICHE(L4),
    "polish:delete_polish": SUPPR(L4),
    "cire:cire_list": LISTE(L5),
    "cire:cire_form": SAISIE(L5),
    "cire:modifier_cire": MODIF(L5),
    "cire:cire_detail": FICHE(L5),
    "cire:delete_cire": SUPPR(L5),
    "check_up:checkup_list": LISTE(L6),
    "check_up:modifier_checkup": MODIF(L6),
    "check_up:checkup_detail": FICHE(L6),
    "check_up:delete_checkup": SUPPR(L6),
    "silent_blocs:silent_list": LISTE(L7),
    "silent_blocs:silent_check": SAISIE(L7),
    "silent_blocs:modifier_silent": MODIF(L7),
    "silent_blocs:silent_detail": FICHE(L7),
    "silent_blocs:delete_silent": SUPPR(L7),
    "essuyage:essuyage_list": LISTE(L8),
    "essuyage:essuyage_form": SAISIE(L8),
    "essuyage:modifier_essuyage": MODIF(L8),
    "essuyage:essuyage_detail": FICHE(L8),
    "essuyage:delete_essuyage": SUPPR(L8),
    "check_up:checkup_track_list": LISTE(L9),
    "check_up:track_check_form": SAISIE(L9),
    "check_up:modifier_checkup_track": MODIF(L9),
    "check_up:checkup_track_detail": FICHE(L9),
    "check_up:delete_checkup_track": SUPPR(L9),
    "nettoyage_interieur:nettoyage_int_list": LISTE(L10),
    "nettoyage_interieur:nettoyage_interieur_view": SAISIE(L10),
    "nettoyage_interieur:modifier_nettoyage_int": MODIF(L10),
    "nettoyage_interieur:nettoyage_int_detail": FICHE(L10),
    "nettoyage_interieur:delete_nettoyage_int": SUPPR(L10),
    "autres_interventions:dashboard_boites": TDB(L11),
    "autres_interventions:dashboard_electricite": TDB(L12),
    "autres_interventions:dashboard_geometrie": TDB(L13),
    "autres_interventions:dashboard_aide_conduite": TDB(L14),
    "autres_interventions:dashboard_transmission": TDB(L15),
    "autres_interventions:dashboard_adblue": TDB(L16),
    "accident:accident_list": LISTE(L17),
    "accident:accident_form": SAISIE(L17),
    "accident:modifier_accident": MODIF(L17),
    "accident:accident_detail": FICHE(L17),
    "accident:delete_accident": SUPPR(L17),
    "preparation_course:dashboard_preparation_course": TDB(L18),
    "pc_moteur:pc_moteur_list": LISTE(L19),
    "pc_moteur:pc_moteur_form": SAISIE(L19),
    "pc_moteur:modifier_pc_moteur": MODIF(L19),
    "pc_moteur:pc_moteur_detail": FICHE(L19),
    "pc_moteur:delete_pc_moteur": SUPPR(L19),
    "pc_arceau:pc_arceau_list": LISTE(L20),
    "pc_arceau:pc_arceau_form": SAISIE(L20),
    "pc_arceau:modifier_pc_arceau": MODIF(L20),
    "pc_arceau:pc_arceau_detail": FICHE(L20),
    "pc_arceau:delete_pc_arceau": SUPPR(L20),
    "pc_extincteur:pc_extincteur_list": LISTE(L21),
    "pc_extincteur:pc_extincteur_form": SAISIE(L21),
    "pc_extincteur:modifier_pc_extincteur": MODIF(L21),
    "pc_extincteur:pc_extincteur_detail": FICHE(L21),
    "pc_extincteur:delete_pc_extincteur": SUPPR(L21),
    "pc_sieges:pc_sieges_list": LISTE(L22),
    "pc_sieges:pc_sieges_form": SAISIE(L22),
    "pc_sieges:modifier_pc_sieges": MODIF(L22),
    "pc_sieges:pc_sieges_detail": FICHE(L22),
    "pc_sieges:delete_pc_sieges": SUPPR(L22),
    "pc_echappement:pc_echappement_list": LISTE(L23),
    "pc_echappement:pc_echappement_form": SAISIE(L23),
    "pc_echappement:modifier_pc_echappement": MODIF(L23),
    "pc_echappement:pc_echappement_detail": FICHE(L23),
    "pc_echappement:delete_pc_echappement": SUPPR(L23),
    "pc_boitier:pc_boitier_list": LISTE(L24),
    "pc_boitier:pc_boitier_form": SAISIE(L24),
    "pc_boitier:modifier_pc_boitier": MODIF(L24),
    "pc_boitier:pc_boitier_detail": FICHE(L24),
    "pc_boitier:delete_pc_boitier": SUPPR(L24),
    "pc_demontage:pc_demontage_list": LISTE(L25),
    "pc_demontage:pc_demontage_form": SAISIE(L25),
    "pc_demontage:modifier_pc_demontage": MODIF(L25),
    "pc_demontage:pc_demontage_detail": FICHE(L25),
    "pc_demontage:delete_pc_demontage": SUPPR(L25),
    "pc_air_jack:pc_air_jack_list": LISTE(L26),
    "pc_air_jack:pc_air_jack_form": SAISIE(L26),
    "pc_air_jack:modifier_pc_air_jack": MODIF(L26),
    "pc_air_jack:pc_air_jack_detail": FICHE(L26),
    "pc_air_jack:delete_pc_air_jack": SUPPR(L26),
    "pc_cablage:pc_cablage_list": LISTE(L27),
    "pc_cablage:pc_cablage_form": SAISIE(L27),
    "pc_cablage:modifier_pc_cablage": MODIF(L27),
    "pc_cablage:pc_cablage_detail": FICHE(L27),
    "pc_cablage:delete_pc_cablage": SUPPR(L27),
    "climatisation:clim_list": LISTE(L28),
    "climatisation:clim_form": SAISIE(L28),
    "climatisation:modifier_clim": MODIF(L28),
    "climatisation:clim_detail": FICHE(L28),
    "climatisation:delete_clim": SUPPR(L28),
    "esp:esp_list": LISTE(L29),
    "esp:esp_form": SAISIE(L29),
    "esp:modifier_esp": MODIF(L29),
    "esp:esp_detail": FICHE(L29),
    "esp:delete_esp": SUPPR(L29),
    "securite:securite_list": LISTE(L30),
    "securite:securite_form": SAISIE(L30),
    "securite:modifier_securite": MODIF(L30),
    "securite:securite_detail": FICHE(L30),
    "securite:delete_securite": SUPPR(L30),
    "moteur:dashboard_moteur": TDB(L31),
    "chaine_distribution:chaine_list": LISTE(L32),
    "chaine_distribution:chaine_form": SAISIE(L32),
    "chaine_distribution:modifier_chaine": MODIF(L32),
    "chaine_distribution:chaine_detail": FICHE(L32),
    "chaine_distribution:delete_chaine": SUPPR(L32),
    "alternateur:alternateur_list": LISTE(L33),
    "alternateur:alternateur_check": SAISIE(L33),
    "alternateur:modifier_alternateur": MODIF(L33),
    "alternateur:alternateur_detail": FICHE(L33),
    "alternateur:delete_alternateur": SUPPR(L33),
    "culasse:culasse_list": LISTE(L34),
    "culasse:culasse_form": SAISIE(L34),
    "culasse:modifier_culasse": MODIF(L34),
    "culasse:culasse_detail": FICHE(L34),
    "culasse:delete_culasse": SUPPR(L34),
    "casse_moteur:casse_list": LISTE(L35),
    "casse_moteur:casse_form": SAISIE(L35),
    "casse_moteur:modifier_casse": MODIF(L35),
    "casse_moteur:casse_detail": FICHE(L35),
    "casse_moteur:delete_casse": SUPPR(L35),
    "turbo:turbo_list": LISTE(L36),
    "turbo:turbo_check": SAISIE(L36),
    "turbo:modifier_turbo": MODIF(L36),
    "turbo:turbo_detail": FICHE(L36),
    "turbo:delete_turbo": SUPPR(L36),
    "rodage:rodage_list": LISTE(L37),
    "rodage:rodage_check": SAISIE(L37),
    "rodage:modifier_rodage": MODIF(L37),
    "rodage:rodage_detail": FICHE(L37),
    "rodage:delete_rodage": SUPPR(L37),
    "remplacement_moteur:remplacement_moteur_list": LISTE(L38),
    "remplacement_moteur:remplacement_moteur_form": SAISIE(L38),
    "remplacement_moteur:remplacement_moteur_detail": FICHE(L38),
    "remplacement_moteur:modifier_remplacement_moteur": MODIF(L38),
    "remplacement_moteur:delete_remplacement_moteur": SUPPR(L38),
    "admission:admission_list": LISTE(L39),
    "admission:admission_check": SAISIE(L39),
    "admission:modifier_admission": MODIF(L39),
    "admission:admission_detail": FICHE(L39),
    "admission:delete_admission": SUPPR(L39),
    "courroie:courroie_list": LISTE(L40),
    "courroie:courroie_form": SAISIE(L40),
    "courroie:modifier_courroie": MODIF(L40),
    "courroie:courroie_detail": FICHE(L40),
    "courroie:delete_courroie": SUPPR(L40),
    "injection:injection_list": LISTE(L41),
    "injection:injection_form": SAISIE(L41),
    "injection:modifier_injection": MODIF(L41),
    "injection:injection_detail": FICHE(L41),
    "injection:delete_injection": SUPPR(L41),
    "allumage:allumage_list": LISTE(L42),
    "allumage:allumage_check": SAISIE(L42),
    "allumage:modifier_allumage": MODIF(L42),
    "allumage:allumage_detail": FICHE(L42),
    "allumage:delete_allumage": SUPPR(L42),
    "bas_moteur:bas_moteur_list": LISTE(L43),
    "bas_moteur:bas_moteur_form": SAISIE(L43),
    "bas_moteur:modifier_bas_moteur": MODIF(L43),
    "bas_moteur:bas_moteur_detail": FICHE(L43),
    "bas_moteur:delete_bas_moteur": SUPPR(L43),
    "metrologie_moteur:metrologie_list": LISTE(L44),
    "metrologie_moteur:metrologie_form": SAISIE(L44),
    "metrologie_moteur:modifier_metrologie": MODIF(L44),
    "metrologie_moteur:metrologie_detail": FICHE(L44),
    "metrologie_moteur:delete_metrologie": SUPPR(L44),
    "lubrification:lubrification_list": LISTE(L45),
    "lubrification:lubrification_form": SAISIE(L45),
    "lubrification:modifier_lubrification": MODIF(L45),
    "lubrification:lubrification_detail": FICHE(L45),
    "lubrification:delete_lubrification": SUPPR(L45),
    "usinage_moteur:usinage_list": LISTE(L46),
    "usinage_moteur:usinage_form": SAISIE(L46),
    "usinage_moteur:modifier_usinage": MODIF(L46),
    "usinage_moteur:usinage_detail": FICHE(L46),
    "usinage_moteur:delete_usinage": SUPPR(L46),
    "bougies:dashboard_bougies": TDB(L47),
    "bougies_allumage:bougies_allumage_list": LISTE(L48),
    "bougies_allumage:bougies_allumage_form": SAISIE(L48),
    "bougies_allumage:modifier_bougies_allumage": MODIF(L48),
    "bougies_allumage:bougies_allumage_detail": FICHE(L48),
    "bougies_allumage:delete_bougies_allumage": SUPPR(L48),
    "bougies_prechauffage:bougies_prechauffage_list": LISTE(L49),
    "bougies_prechauffage:bougies_prechauffage_form": SAISIE(L49),
    "bougies_prechauffage:modifier_bougies_prechauffage": MODIF(L49),
    "bougies_prechauffage:bougies_prechauffage_detail": FICHE(L49),
    "bougies_prechauffage:delete_bougies_prechauffage": SUPPR(L49),
    "montage_turbo:montage_turbo_list": LISTE(L50),
    "montage_turbo:montage_turbo_form": SAISIE(L50),
    "montage_turbo:modifier_montage_turbo": MODIF(L50),
    "montage_turbo:montage_turbo_detail": FICHE(L50),
    "montage_turbo:delete_montage_turbo": SUPPR(L50),
    "electronique_moteur:electronique_list": LISTE(L51),
    "electronique_moteur:electronique_form": SAISIE(L51),
    "electronique_moteur:modifier_electronique": MODIF(L51),
    "electronique_moteur:electronique_detail": FICHE(L51),
    "electronique_moteur:delete_electronique": SUPPR(L51),
    "diagnostic_adblue:diagnostic_adblue_list": LISTE(L52),
    "diagnostic_adblue:diagnostic_adblue_form": SAISIE(L52),
    "diagnostic_adblue:modifier_diagnostic_adblue": MODIF(L52),
    "diagnostic_adblue:diagnostic_adblue_detail": FICHE(L52),
    "diagnostic_adblue:delete_diagnostic_adblue": SUPPR(L52),
    "tuyaux_adblue:tuyaux_adblue_list": LISTE(L53),
    "tuyaux_adblue:tuyaux_adblue_form": SAISIE(L53),
    "tuyaux_adblue:modifier_tuyaux_adblue": MODIF(L53),
    "tuyaux_adblue:tuyaux_adblue_detail": FICHE(L53),
    "tuyaux_adblue:delete_tuyaux_adblue": SUPPR(L53),
    "reservoir_adblue:reservoir_adblue_list": LISTE(L54),
    "reservoir_adblue:reservoir_adblue_form": SAISIE(L54),
    "reservoir_adblue:modifier_reservoir_adblue": MODIF(L54),
    "reservoir_adblue:reservoir_adblue_detail": FICHE(L54),
    "reservoir_adblue:delete_reservoir_adblue": SUPPR(L54),
    "pompe_adblue:pompe_adblue_list": LISTE(L55),
    "pompe_adblue:pompe_adblue_form": SAISIE(L55),
    "pompe_adblue:modifier_pompe_adblue": MODIF(L55),
    "pompe_adblue:pompe_adblue_detail": FICHE(L55),
    "pompe_adblue:delete_pompe_adblue": SUPPR(L55),
    "ajout_adblue:ajout_adblue_list": LISTE(L56),
    "ajout_adblue:ajout_adblue_form": SAISIE(L56),
    "ajout_adblue:modifier_ajout_adblue": MODIF(L56),
    "ajout_adblue:ajout_adblue_detail": FICHE(L56),
    "ajout_adblue:delete_ajout_adblue": SUPPR(L56),
    "geometrie_course:geocourse_list": LISTE(L57),
    "geometrie_course:geocourse_check": SAISIE(L57),
    "geometrie_course:geocourse_detail": FICHE(L57),
    "geometrie_course:modifier_geocourse": MODIF(L57),
    "geometrie_course:delete_geocourse": SUPPR(L57),
    "refroidissement:ref_list": LISTE(L58),
    "refroidissement:ref_form": SAISIE(L58),
    "refroidissement:modifier_ref": MODIF(L58),
    "refroidissement:ref_detail": FICHE(L58),
    "echappement:dashboard_echappement": TDB(L59),
    "echappement:echappement_list": LISTE(L59),
    "echappement:echappement_check": SAISIE(L59),
    "echappement:modifier_echappement": MODIF(L59),
    "echappement:echappement_detail": FICHE(L59),
    "echappement:delete_echappement": SUPPR(L59),
    "injecteur_adblue:injecteur_adblue_list": LISTE(L60),
    "injecteur_adblue:injecteur_adblue_form": SAISIE(L60),
    "injecteur_adblue:modifier_injecteur_adblue": MODIF(L60),
    "injecteur_adblue:injecteur_adblue_detail": FICHE(L60),
    "injecteur_adblue:delete_injecteur_adblue": SUPPR(L60),
    "tuyaux_fap:tuyaux_fap_list": LISTE(L61),
    "tuyaux_fap:tuyaux_fap_form": SAISIE(L61),
    "tuyaux_fap:modifier_tuyaux_fap": MODIF(L61),
    "tuyaux_fap:tuyaux_fap_detail": FICHE(L61),
    "tuyaux_fap:delete_tuyaux_fap": SUPPR(L61),
    "sonde_fap_aval:sonde_fap_aval_list": LISTE(L62),
    "sonde_fap_aval:sonde_fap_aval_form": SAISIE(L62),
    "sonde_fap_aval:modifier_sonde_fap_aval": MODIF(L62),
    "sonde_fap_aval:sonde_fap_aval_detail": FICHE(L62),
    "sonde_fap_aval:delete_sonde_fap_aval": SUPPR(L62),
    "silencieux:silencieux_list": LISTE(L63),
    "silencieux:silencieux_form": SAISIE(L63),
    "silencieux:modifier_silencieux": MODIF(L63),
    "silencieux:silencieux_detail": FICHE(L63),
    "silencieux:delete_silencieux": SUPPR(L63),
    "filtre_particules:filtre_particules_list": LISTE(L64),
    "filtre_particules:filtre_particules_form": SAISIE(L64),
    "filtre_particules:modifier_filtre_particules": MODIF(L64),
    "filtre_particules:filtre_particules_detail": FICHE(L64),
    "filtre_particules:delete_filtre_particules": SUPPR(L64),
    "collecteur:collecteur_list": LISTE(L65),
    "collecteur:collecteur_form": SAISIE(L65),
    "collecteur:modifier_collecteur": MODIF(L65),
    "collecteur:collecteur_detail": FICHE(L65),
    "collecteur:delete_collecteur": SUPPR(L65),
    "regeneration_fap:regeneration_fap_list": LISTE(L66),
    "regeneration_fap:regeneration_fap_form": SAISIE(L66),
    "regeneration_fap:modifier_regeneration_fap": MODIF(L66),
    "regeneration_fap:regeneration_fap_detail": FICHE(L66),
    "regeneration_fap:delete_regeneration_fap": SUPPR(L66),
    "valves_echappement:valves_echappement_list": LISTE(L67),
    "valves_echappement:valves_echappement_form": SAISIE(L67),
    "valves_echappement:modifier_valves_echappement": MODIF(L67),
    "valves_echappement:valves_echappement_detail": FICHE(L67),
    "valves_echappement:delete_valves_echappement": SUPPR(L67),
    "sonde_fap_amont:sonde_fap_amont_list": LISTE(L68),
    "sonde_fap_amont:sonde_fap_amont_form": SAISIE(L68),
    "sonde_fap_amont:modifier_sonde_fap_amont": MODIF(L68),
    "sonde_fap_amont:sonde_fap_amont_detail": FICHE(L68),
    "sonde_fap_amont:delete_sonde_fap_amont": SUPPR(L68),
    "silent_blocs_echappement:silent_blocs_echappement_list": LISTE(L69),
    "silent_blocs_echappement:silent_blocs_echappement_form": SAISIE(L69),
    "silent_blocs_echappement:modifier_silent_blocs_echappement": MODIF(L69),
    "silent_blocs_echappement:silent_blocs_echappement_detail": FICHE(L69),
    "silent_blocs_echappement:delete_silent_blocs_echappement": SUPPR(L69),
    "sonde_lambda_aval:sonde_lambda_aval_list": LISTE(L70),
    "sonde_lambda_aval:sonde_lambda_aval_form": SAISIE(L70),
    "sonde_lambda_aval:modifier_sonde_lambda_aval": MODIF(L70),
    "sonde_lambda_aval:sonde_lambda_aval_detail": FICHE(L70),
    "sonde_lambda_aval:delete_sonde_lambda_aval": SUPPR(L70),
    "catalyseur:catalyseur_list": LISTE(L71),
    "catalyseur:catalyseur_form": SAISIE(L71),
    "catalyseur:modifier_catalyseur": MODIF(L71),
    "catalyseur:catalyseur_detail": FICHE(L71),
    "catalyseur:delete_catalyseur": SUPPR(L71),
    "pot_denox:pot_denox_list": LISTE(L72),
    "pot_denox:pot_denox_form": SAISIE(L72),
    "pot_denox:modifier_pot_denox": MODIF(L72),
    "pot_denox:pot_denox_detail": FICHE(L72),
    "pot_denox:delete_pot_denox": SUPPR(L72),
    "sonde_lambda_amont:sonde_lambda_amont_list": LISTE(L73),
    "sonde_lambda_amont:sonde_lambda_amont_form": SAISIE(L73),
    "sonde_lambda_amont:modifier_sonde_lambda_amont": MODIF(L73),
    "sonde_lambda_amont:sonde_lambda_amont_detail": FICHE(L73),
    "sonde_lambda_amont:delete_sonde_lambda_amont": SUPPR(L73),
    "capteur_fap:capteur_fap_list": LISTE(L74),
    "capteur_fap:capteur_fap_form": SAISIE(L74),
    "capteur_fap:modifier_capteur_fap": MODIF(L74),
    "capteur_fap:capteur_fap_detail": FICHE(L74),
    "capteur_fap:delete_capteur_fap": SUPPR(L74),
    "roulement:roulement_list": LISTE(L75),
    "roulement:roulement_check": SAISIE(L75),
    "roulement:roulement_detail": FICHE(L75),
    "roulement:modifier_roulement": MODIF(L75),
    "roulement:delete_roulement": SUPPR(L75),
    "banc_puissance:banc_list": LISTE(L76),
    "banc_puissance:banc_check": SAISIE(L76),
    "banc_puissance:banc_detail": FICHE(L76),
    "banc_puissance:modifier_banc": MODIF(L76),
    "banc_puissance:delete_banc": SUPPR(L76),
    "batterie:batterie_list": LISTE(L77),
    "batterie:batterie_form": SAISIE(L77),
    "batterie:modifier_batterie": MODIF(L77),
    "batterie:batterie_detail": FICHE(L77),
    "batterie:delete_batterie": SUPPR(L77),
    "boitier_electronique:boitier_list": LISTE(L78),
    "boitier_electronique:boitier_form": SAISIE(L78),
    "boitier_electronique:modifier_boitier": MODIF(L78),
    "boitier_electronique:boitier_detail": FICHE(L78),
    "boitier_electronique:delete_boitier": SUPPR(L78),
    "embrayage:embrayage_list": LISTE(L79),
    "embrayage:embrayage_form": SAISIE(L79),
    "embrayage:modifier_embrayage": MODIF(L79),
    "embrayage:embrayage_detail": FICHE(L79),
    "embrayage:delete_embrayage": SUPPR(L79),
    "boite_transfert:transfert_list": LISTE(L80),
    "boite_transfert:transfert_check": SAISIE(L80),
    "boite_transfert:transfert_detail": FICHE(L80),
    "boite_transfert:modifier_transfert": MODIF(L80),
    "boite_transfert:delete_transfert": SUPPR(L80),
    "aide_stationnement:aide_stationnement_list": LISTE(L81),
    "aide_stationnement:aide_stationnement_form": SAISIE(L81),
    "aide_stationnement:modifier_aide_stationnement": MODIF(L81),
    "aide_stationnement:aide_stationnement_detail": FICHE(L81),
    "aide_stationnement:delete_aide_stationnement": SUPPR(L81),
    "boite_de_vitesse:dashboard_boite": TDB(L82),
    "boite_de_vitesse:boite_list": LISTE(L82),
    "boite_de_vitesse:boite_check": SAISIE(L82),
    "boite_de_vitesse:modifier_boite": MODIF(L82),
    "boite_de_vitesse:boite_detail": FICHE(L82),
    "boite_de_vitesse:delete_boite": SUPPR(L82),
    "casse_boite:casse_list": LISTE(L83),
    "casse_boite:casse_form": SAISIE(L83),
    "casse_boite:modifier_casse": MODIF(L83),
    "casse_boite:casse_detail": FICHE(L83),
    "casse_boite:delete_casse": SUPPR(L83),
    "courroie_accessoires:courroie_list": LISTE(L84),
    "courroie_accessoires:courroie_access_form": SAISIE(L84),
    "courroie_accessoires:modifier_courroie_access": MODIF(L84),
    "courroie_accessoires:courroie_access_detail": FICHE(L84),
    "courroie_accessoires:delete_cour_access": SUPPR(L84),
    "abs:abs_list": LISTE(L85),
    "abs:abs_form": SAISIE(L85),
    "abs:modifier_abs": MODIF(L85),
    "abs:abs_detail": FICHE(L85),
    "abs:delete_abs": SUPPR(L85),
    "arbre_transmission:arbre_list": LISTE(L86),
    "arbre_transmission:arbre_check": SAISIE(L86),
    "arbre_transmission:arbre_detail": FICHE(L86),
    "arbre_transmission:modifier_arbre": MODIF(L86),
    "arbre_transmission:delete_arbre": SUPPR(L86),
    "cardan:cardan_list": LISTE(L87),
    "cardan:cardan_check": SAISIE(L87),
    "cardan:cardan_detail": FICHE(L87),
    "cardan:modifier_cardan": MODIF(L87),
    "cardan:delete_cardan": SUPPR(L87),
    "fusibles:fusibles_list": LISTE(L88),
    "fusibles:fusibles_form": SAISIE(L88),
    "fusibles:modifier_fusibles": MODIF(L88),
    "fusibles:fusibles_detail": FICHE(L88),
    "fusibles:delete_fusibles": SUPPR(L88),
    "demarreur:demarreur_list": LISTE(L89),
    "demarreur:demarreur_form": SAISIE(L89),
    "demarreur:modifier_demarreur": MODIF(L89),
    "demarreur:demarreur_detail": FICHE(L89),
    "demarreur:delete_demarreur": SUPPR(L89),
    "bte_auto:dashboard_bte_auto": TDB(L90),
    "bte_auto:bte_auto_list": LISTE(L90),
    "bte_auto:bte_auto_check": SAISIE(L90),
    "bte_auto:modifier_bte_auto": MODIF(L90),
    "bte_auto:bte_auto_detail": FICHE(L90),
    "bte_auto:delete_bte_auto": SUPPR(L90),
    "remplacement_bte_auto:remplacement_bte_auto_list": LISTE(L91),
    "remplacement_bte_auto:remplacement_bte_auto_form": SAISIE(L91),
    "remplacement_bte_auto:remplacement_bte_auto_detail": FICHE(L91),
    "remplacement_bte_auto:modifier_remplacement_bte_auto": MODIF(L91),
    "remplacement_bte_auto:delete_remplacement_bte_auto": SUPPR(L91),
    "suspension:dashboard_suspension": TDB(L92),
    "suspension_sport:suspension_sport_list": LISTE(L93),
    "suspension_sport:suspension_sport_form": SAISIE(L93),
    "suspension_sport:modifier_suspension_sport": MODIF(L93),
    "suspension_sport:suspension_sport_detail": FICHE(L93),
    "suspension_sport:delete_suspension_sport": SUPPR(L93),
    "suspension_origine:suspension_origine_list": LISTE(L94),
    "suspension_origine:suspension_origine_form": SAISIE(L94),
    "suspension_origine:modifier_suspension_origine": MODIF(L94),
    "suspension_origine:suspension_origine_detail": FICHE(L94),
    "suspension_origine:delete_suspension_origine": SUPPR(L94),
    "vitrage:vitrage_list": LISTE(L95),
    "vitrage:vitrage_check": SAISIE(L95),
    "vitrage:vitrage_detail": FICHE(L95),
    "vitrage:modifier_vitrage": MODIF(L95),
    "vitrage:delete_vitrage": SUPPR(L95),
    "ventilation:ventilation_list": LISTE(L96),
    "ventilation:ventilation_form": SAISIE(L96),
    "ventilation:modifier_ventilation": MODIF(L96),
    "ventilation:ventilation_detail": FICHE(L96),
    "ventilation:delete_ventilation": SUPPR(L96),
    "niveaux:niveaux_list": LISTE(L97),
    "niveaux:niveau_form_view": SAISIE(L97),
    "niveaux:modifier_niveaux": MODIF(L97),
    "niveaux:niveaux_detail": FICHE(L97),
    "niveaux:delete_niveau": SUPPR(L97),
    "freins:freins_list": LISTE(L98),
    "freins:freins_check": SAISIE(L98),
    "freins:modifier_freins": MODIF(L98),
    "freins:freins_detail": FICHE(L98),
    "freins:delete_freins": SUPPR(L98),
    "jeux_pieces:jeux_pieces_list": LISTE(L99),
    "jeux_pieces:modifier_jeux_pieces": MODIF(L99),
    "jeux_pieces:jeux_pieces_detail": FICHE(L99),
    "jeux_pieces:delete_jeux": SUPPR(L99),
    "eclairage:eclairage_list": LISTE(L100),
    "eclairage:eclairage_check_view": SAISIE(L100),
    "eclairage:modifier_eclairage": MODIF(L100),
    "eclairage:eclairage_detail": FICHE(L100),
    "eclairage:delete_eclairage": SUPPR(L100),
    "pneus:pneus_list": LISTE(L101),
    "pneus:modifier_pneus": MODIF(L101),
    "pneus:pneus_detail": FICHE(L101),
    "pneus:delete_pneus": SUPPR(L101),
    "crevaison:crevaison_list": LISTE(L102),
    "crevaison:crevaison_check": SAISIE(L102),
    "crevaison:crevaison_detail": FICHE(L102),
    "crevaison:modifier_crevaison": MODIF(L102),
    "crevaison:delete_crevaison": SUPPR(L102),
    "systeme_freinage:dashboard_freinage": TDB(L103),
    "tambours:tambours_list": LISTE(L104),
    "tambours:tambours_form": SAISIE(L104),
    "tambours:modifier_tambours": MODIF(L104),
    "tambours:tambours_detail": FICHE(L104),
    "tambours:delete_tambours": SUPPR(L104),
    "frein_main:frein_main_list": LISTE(L105),
    "frein_main:frein_main_form": SAISIE(L105),
    "frein_main:modifier_frein_main": MODIF(L105),
    "frein_main:frein_main_detail": FICHE(L105),
    "frein_main:delete_frein_main": SUPPR(L105),
    "renovation_machoires:renovation_machoires_list": LISTE(L106),
    "renovation_machoires:renovation_machoires_form": SAISIE(L106),
    "renovation_machoires:modifier_renovation_machoires": MODIF(L106),
    "renovation_machoires:renovation_machoires_detail": FICHE(L106),
    "renovation_machoires:delete_renovation_machoires": SUPPR(L106),
    "frein_main_hydraulique:frein_main_hydraulique_list": LISTE(L107),
    "frein_main_hydraulique:frein_main_hydraulique_form": SAISIE(L107),
    "frein_main_hydraulique:modifier_frein_main_hydraulique": MODIF(L107),
    "frein_main_hydraulique:frein_main_hydraulique_detail": FICHE(L107),
    "frein_main_hydraulique:delete_frein_main_hydraulique": SUPPR(L107),
    "nettoyage_freins:nettoyage_freins_list": LISTE(L108),
    "nettoyage_freins:nettoyage_freins_form": SAISIE(L108),
    "nettoyage_freins:modifier_nettoyage_freins": MODIF(L108),
    "nettoyage_freins:nettoyage_freins_detail": FICHE(L108),
    "nettoyage_freins:delete_nettoyage_freins": SUPPR(L108),
    "carrosserie_interne:carrosserie_interne_list": LISTE(L109),
    "carrosserie_interne:carrosserie_interne_create": SAISIE(L109),
    "carrosserie_interne:modifier_carrosserie_interne": MODIF(L109),
    "carrosserie_interne:carrosserie_interne_detail": FICHE(L109),
    "carrosserie_interne:delete_carrosserie_interne": SUPPR(L109),
    "entretien:entretien_list": LISTE(L110),
    "entretien:modifier_entretien": MODIF(L110),
    "entretien:entretien_detail": FICHE(L110),
    "entretien:delete_entretien": SUPPR(L110),
}
