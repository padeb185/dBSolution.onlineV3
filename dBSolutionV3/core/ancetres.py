"""
Véhicules ancêtres (oldtimers) : plaque, conditions et taxes, par pays et par région.

    statut_ancetre(exemplaire)  ->  {"pays", "age_ans", "eligible", "plaque_ancetre", "regles", "regions": [...]}

Seuls les montants relevés dans les sources officielles citées sont donnés ; un montant non relevé vaut None
(« voir la source »). Les montants régionaux belges sont indexés chaque année au 1er juillet : la période de
validité est indiquée avec chaque montant.

Belgique (sources lues le 28/12/2026) :
  - SPF Mobilité (mobilit.belgium.be, « Immatriculer un ancêtre – plaque O ») : véhicule mis en circulation
    depuis plus de 30 ans, plaque dont le groupe de lettres commence par « O », contrôle technique « ancêtre ».
    Entre 25 et 30 ans : peut rester sous plaque O s'il y était déjà (même titulaire). Catégorie L (motos,
    cyclomoteurs, quadricycles) : ancêtre dès 25 ans, sans la règle des 30 ans ni le contrôle « ancêtre ».
  - Usages interdits (vlaanderen.be, « Gebruik van een oldtimer ») : usage commercial et professionnel,
    domicile-travail ou domicile-école, transport rémunéré de personnes, outil ou moyen de travail,
    missions d'intervention.
  - Wallonie (finances.wallonie.be, barème de la taxe de circulation ; wallonie.be) : taxe de circulation
    forfaitaire 46,70 € du 01/07/2025 au 30/06/2026 (véhicules de plus de 30 ans sous plaque O) ;
    TMC forfaitaire 61,50 € ; éco-malus ramené à 0.
  - Flandre (vlaanderen.be) : taxe de circulation annuelle forfaitaire 109,73 € du 01/07/2026 au 30/06/2027
    (105,42 € en 2025-2026), selon l'âge seulement (plus de 30 ans), sans exiger la plaque O ; à partir du
    01/01/2027 : 73,71 €, avec plaque O et ses conditions. BIV : forfait unique (montant non relevé).
  - Bruxelles (be.brussels) : véhicule ancêtre = plus de 30 ans, sous plaque O ; montants publiés sur MyTax
    (non relevés).
France (service-public.gouv.fr, « Certificat d'immatriculation véhicule de collection ») : 30 ans ou plus,
  plus produit, caractéristiques d'origine ; contrôle technique tous les 5 ans (véhicules mis en circulation à
  partir de 1960). Pas de taxe annuelle de circulation pour une voiture particulière ; coût de la carte grise
  collection non relevé.
Allemagne (KraftStG § 9, cité par finanztip.de / bussgeldkatalog.org) : H-Kennzeichen dès 30 ans depuis la
  première immatriculation, expertise « Oldtimer-Gutachten » ; taxe annuelle forfaitaire 191,73 € (voitures)
  et 46,02 € (motos).
Pays-Bas (belastingdienst.nl ; rijksoverheid.nl) : exonération de la MRB si première admission avant le
  01/01/1988 et 40 ans ou plus ; à partir du 01/01/2028, seulement pour les véhicules d'avant 1988.
Luxembourg (snca.public.lu, fiche « classification d'un véhicule historique ») : plus de 30 ans depuis la
  première mise en circulation, type plus produit, rapport d'expertise ; mention « véhicule historique » sur le
  certificat ; montant de la taxe non relevé.
Royaume-Uni (gov.uk/historic-vehicles) : classe fiscale « historic » pour les véhicules construits avant le
  01/01/1986 (plus de taxe à partir du 01/04/2026, sur demande) ; pas de MOT au-delà de 40 ans sans
  modification substantielle.
Italie (MEF, circolare 14/06/2019 ; régions) : bollo — exonération dès 30 ans (régions) ; 20 à 29 ans avec
  certificat de rilevanza storica annoté sur la carte de circulation : réduction de 50 % ; forfait de circulation
  selon la région.
Espagne (dgt.es ; Real Decreto 892/2024) : véhicule historique dès 30 ans depuis la fabrication ou la première
  immatriculation, état d'origine, type plus produit ; « usage occasionnel » = 96 jours par an au plus.
États-Unis : règles par État (etat_us) ; Californie (DMV, VC § 5004) : Historical Vehicle plates, au moins
  25 ans, construit après 1922, intérêt historique, usage limité (expositions, défilés, clubs) ; VLF annuelle
  fixe de 2 $ ; 25 $ à la première délivrance.
Texas (TxDMV, formulaire VTR-54 ; Transp. Code § 504.502) : Antique plates dès 25 ans, objet de collection
  utilisé seulement pour expositions, clubs, défilés ; plaque pour 5 ans ; 10 $ par année restante de la période
  de 5 ans (8 $ avant 1921).
Floride (FLHSMV, formulaire 83045 ; F.S. § 320.086) : plaque Antique permanente pour un véhicule historique de
  30 ans ou plus utilisé seulement en expositions, défilés ou présentations publiques ; montants non relevés.
New York (dmv.ny.gov) : Historical plates pour un véhicule construit plus de 25 ans avant l'année en cours,
  objet de collection ou d'exposition, pas pour les trajets quotidiens ; plaques commençant ou finissant par
  HX (voitures, camionnettes) ou HM (motos) ; 28,75 $ si déjà immatriculé à votre nom, sinon 53,75 $
  (+ 25 $ par an dans le district MCTD).
Pennsylvanie (PennDOT, fiche « Antique, Classic Vehicles » ; 75 Pa.C.S. § 1340 et § 1923) : antique = construit
  plus de 25 ans avant l'année en cours, conforme aux spécifications du constructeur ; 75 $, sans redevance
  annuelle ; plaque valable tant que le propriétaire ne change pas ; autre véhicule immatriculé normalement
  pour les déplacements personnels.
Illinois (625 ILCS 5/3-804.01) : antique ou « expanded-use antique » pour un véhicule de plus de 25 ans ;
  montants non relevés.
Ohio (BMV ; ORC 4503.181) : Historical Vehicle plates dès 25 ans, objet de collection ; clubs, expositions,
  circuits, défilés, trajets vers l'entretien ; 10 $ au lieu de la taxe annuelle ; plaques valables sans
  renouvellement.
Géorgie (O.C.G.A. 40-2-77) : antique / hobby / special interest dès 25 ans ; montants non relevés.
Caroline du Nord (NCDOT) : Antique plates dès 30 ans ; expositions, clubs, défilés ; exemptées des contrôles
  annuels de sécurité et d'émissions ; montants non relevés.
Michigan (SOS ; MCL 257.803a) : Historical plates dès 26 ans, objet de collection ; clubs, défilés, salons ; 30 $.
New Jersey (MVC) : Historic plates dès 25 ans, exposition et éducation ; 44 $ ; renouvellement tous les 3 ans
  sans frais ; exemptées de contrôle technique.
Virginie (DMV ; Code § 46.2-730) : Antique plates dès 25 années modèle au 1er janvier ; 50 $ une fois ; clubs,
  expositions, circuits, défilés, balades occasionnelles à 250 miles au plus du domicile ; autre véhicule exigé.
Washington (DOL ; RCW 46.18.220) : Collector Vehicle plates dès 30 ans ; clubs, expositions, circuits, défilés,
  conduite occasionnelle ; 35 $ ; plaques valables pour la vie du véhicule.
Arizona (A.R.S. § 28-2484) : Historic Vehicle plates dès 25 ans (année modèle) ; montants non relevés.
Massachusetts (RMV) : Antique plates, plus de 25 ans, expositions, clubs, défilés ; montants non relevés.
Tennessee (Department of Revenue ; T.C.A. § 55-4-111) : plus de 25 ans, moteur et carrosserie non modifiés ;
  transport général seulement le samedi, le dimanche et les jours fériés fédéraux ; 32,75 $ + frais du comté.
Indiana (BMV ; IC 9-18.5-34) : Historic plate dès 25 ans, sans frais de plaque ; frais d'immatriculation et
  taxes d'accise habituels ; immatriculation « collector » à tarif réduit possible.
Missouri (DOR ; RSMo § 301.131) : 25 ans, objet de collection, exposition et éducation ; immatriculation
  permanente ; trajets vers la réparation (100 miles) et 1 000 miles par an pour usage personnel.
Maryland (MVA) : depuis le 01/07/2025, année modèle 1999 ou avant, non modifié ; 55,50 $ ; plus de 60 ans :
  50 $ une seule fois ; pas pour les trajets quotidiens.
Wisconsin (WisDOT) : Collector plates dès 20 ans, carrosserie d'origine, autre véhicule exigé ; plaques sans
  expiration ; 50 $ une fois + deux fois la redevance annuelle.
Colorado (DMV, formulaire DR 2839) : collector's item dès 32 années modèle ; immatriculation pour 5 ans ;
  1975 et avant : sans contrôle d'émissions ; 1976 et après : contrôle tous les 5 ans.
Minnesota (DPS-DVS) : Collector plates dès 20 années modèle (après 1935) ; pas de transport général, pas de
  limite de kilométrage ; plaques 13,50 $ (une) / 15,50 $ (deux) ; taxe forfaitaire de 150 $ au lieu de la taxe
  de vente ; 25 $ de taxe d'immatriculation une fois ; immatriculation sans expiration.
Caroline du Sud (SCDMV) : Antique dès 25 ans, clubs/expositions/défilés, pas de transport général ; 10 $
  (valide tant que propriétaire) ; titre « Antique » 15 $ ; plaques Year of Manufacture dès 30 ans.
Alabama (ADOR) : Vintage Vehicle plus de 30 ans, objet de collection ; plaques permanentes 10 $ (§ 40-12-290).
Louisiane (OMV, politique 1.00) : Antique dès 35 ans ; plaque à vie 25 $ + 8 $ + 3,50 $ ; 1 000 $ avec exonération
  de taxe de vente (depuis le 01/07/2025).
Kentucky (KRS 186.043) : Historic Motor Vehicle dès 25 ans ; 56 $ pour deux plaques, sans renouvellement.
Oregon (DMV, chapitre M au 01/07/2026) : Special Interest dès 25 ans, Antique au-delà de la moitié des années
  depuis 1900 ; 100 $ immatriculation permanente.
Oklahoma (Service Oklahoma, formulaire 763) : Antique/Classic dès 25 ans ; 20,50 $ / an ou 87,50 $ / 10 ans.
Connecticut (DMV) : Early American dès 20 ans, non modifié ; enregistrement « classic » 120 $ + frais.
Utah (DMV) : Vintage dès 30 ans ; 1982 et avant : 40 $ une fois ; 1983 et après : 45 $ / an.
Iowa (Code 321.115) : Antique dès 25 ans ; redevance annuelle habituelle ; usage limité pour camions et camping-cars.
Nevada (DMV) : Classic Vehicle dès 25 ans, 5 000 miles par an au plus ; 36 $ puis 10 $ par an ; assurance collection.
Arkansas (DFA) : Antique dès 30 ans, essentiellement d'origine ; montant non publié.
Mississippi (DOR, § 27-19-47) : Antique plus de 25 ans ; 28 $ une fois ; exonéré de taxe ad valorem.
Kansas (KDOR, K.S.A. 8-172) : Antique dès 35 années modèle ; 40 $ une fois ; taxe foncière annuelle.
Nouveau-Mexique (MVD) : Horseless Carriage dès 35 ans ; 14,50 $ puis 9,50 $ tous les 5 ans ; plaque d'année dès 30 ans.
Nebraska (DMV) : Historical dès 30 ans ; 72,20 $ (premier véhicule) ; autre véhicule immatriculé exigé.
Idaho (I.C. 49-406A) : Idaho Classic dès 30 ans (Old Timer avant 1943) ; 25 $ de programme + plaque.
Virginie-Occidentale (Code 17A-10-3a) : Antique plus de 25 ans, objet de collection ; 2 $ par an ; plaque 35 $ / 10 ans.
Hawaï (HRS 249) : Horseless Carriage dès 35 ans, d'origine ; plaque permanente 10 $ ; taxes de comté au poids.
New Hampshire (RSA 259:4, 261:141) : Antique plus de 25 ans ; 16 $ d'immatriculation d'État.
Maine (BMV) : Antique Auto plus de 25 ans (1916 et après) ; 30 $ + taxe d'accise municipale.
Montana (MCA 61-3-411) : Vintage plus de 30 ans (Pioneer : 1933 et avant) ; immatriculation permanente possible.
Rhode Island (DMV) : Antique dès 25 ans, pas le véhicule principal ; renouvellement tous les 2 ans.
Delaware (21 Del.C. § 2196) : Antique plus de 25 ans ; 25 $ une fois + immatriculation habituelle.
Dakota du Sud (SDCL 32-5-77) : Historical ; 10 $, plaques permanentes ; occasions spéciales seulement.
Dakota du Nord (NDCC 39-04-10.4) : Antique dès 40 ans, 10 $ une fois (Collector dès 25 ans).
Alaska (DMV) : Historic dès 30 ans ; 10 $ une fois, sans renouvellement.
Vermont (DMV, règle 27) : Antique/Exhibition dès 25 ans ; 28 $ par an ; contrôle de sécurité annuel.
Wyoming (WYDOT) : Pioneer dès 25 ans, 1 an de résidence ; 10 $.
Les 50 États sont couverts ; autres pays : à compléter.
"""
import re
from datetime import date
from decimal import Decimal

from django.utils.translation import gettext_lazy as _

# Plaque ancêtre belge : groupe de lettres commençant par O (1-OAB-123, O-AAA-001)
_BE_PLAQUE_O = re.compile(r"^\d?O[A-Z]{2,3}\d{3}$")

SOURCES_BE = [
    ("SPF Mobilité – Immatriculer un ancêtre (plaque O)",
     "https://mobilit.belgium.be/fr/route/immatriculer/immatriculer/immatriculer-un-ancetre-plaque-o"),
    ("Vlaanderen – Gebruik van een oldtimer",
     "https://www.vlaanderen.be/mobiliteit-en-openbare-werken/auto-en-motor/oldtimers/gebruik-van-een-oldtimer"),
]

REGLES = {
    "BE": {
        "libelle_plaque": _("Plaque « O » (ancêtre) : groupe de lettres commençant par O, ex. 1-OAB-123"),
        "age_min": 30,
        "age_min_categorie_l": 25,
        "conditions": [
            _("Plus de 30 ans depuis la première mise en circulation."),
            _("Contrôle technique « ancêtre » avant l'immatriculation sous plaque O."),
            _("Entre 25 et 30 ans : peut rester sous plaque O s'il y était déjà (même titulaire)."),
            _("Motos, cyclomoteurs, quadricycles (catégorie L) : ancêtre dès 25 ans."),
            _("Pas de limite de distance ni d'interdiction de nuit (levées depuis juillet 2013)."),
        ],
        "usages_interdits": [
            _("Usage commercial ou professionnel"),
            _("Trajets domicile-travail ou domicile-école"),
            _("Transport rémunéré de personnes"),
            _("Utilisation comme outil ou moyen de travail, missions d'intervention"),
        ],
        "sources": SOURCES_BE,
        "regions": [
            {
                "code": "wallonie", "nom": _("Wallonie"),
                "tmc": Decimal("61.50"), "tmc_note": _("Forfait (30 ans au 1er mois de l'immatriculation, plaque O)"),
                "tc": Decimal("46.70"), "tc_periode": _("du 01/07/2025 au 30/06/2026 (indexé au 1er juillet)"),
                "notes": [_("Éco-malus ramené à 0."),
                          _("Plaque O nécessaire pour la taxation forfaitaire.")],
                "source": ("SPW Finances – barème de la taxe de circulation",
                           "https://finances.wallonie.be/files/bar%c3%a8mes%20taxes%20v%c3%a9hicules-1/baremes_taxe_de_circulation.pdf"),
                "plaque_o_requise": True,
            },
            {
                "code": "flandre", "nom": _("Flandre"),
                "tmc": None, "tmc_note": _("BIV forfaitaire unique (montant : voir la source)"),
                "tc": Decimal("109.73"), "tc_periode": _("du 01/07/2026 au 30/06/2027"),
                "notes": [_("Jusqu'au 31/12/2026 : forfait selon l'âge seulement, plaque O non exigée."),
                          _("À partir du 01/01/2027 : 73,71 €, plaque O et ses conditions exigées.")],
                "source": ("Vlaanderen – Verkeersbelastingen voor oldtimers",
                           "https://www.vlaanderen.be/belastingen-en-begroting/vlaamse-belastingen/verkeersbelastingen/verkeersbelastingen-voor-oldtimers"),
                "plaque_o_requise": False,
            },
            {
                "code": "bruxelles", "nom": _("Bruxelles"),
                "tmc": None, "tmc_note": _("Montant : voir MyTax"),
                "tc": None, "tc_periode": _("montants publiés sur MyTax (indexés au 1er juillet)"),
                "notes": [_("Ancêtre : plus de 30 ans, sous plaque O.")],
                "source": ("Bruxelles – Véhicule ancêtre",
                           "https://be.brussels/fr/transport-mobilite/permis-de-conduire-et-immatriculation/controle-technique/ancetre"),
                "plaque_o_requise": True,
            },
        ],
    },
}

REGLES["FR"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Certificat d'immatriculation « véhicule de collection » (mention sur la carte grise)"),
    "age_min": 30, "age_min_categorie_l": 30,
    "conditions": [
        _("30 ans ou plus depuis la première immatriculation."),
        _("Modèle qui n'est plus produit, caractéristiques techniques d'origine."),
        _("Attestation de la FFVE (ou du constructeur) jointe à la demande."),
        _("Contrôle technique tous les 5 ans (véhicules mis en circulation à partir de 1960)."),
    ],
    "usages_interdits": [],
    "sources": [("Service-public.fr – Véhicule de collection",
                 "https://www.service-public.gouv.fr/particuliers/vosdroits/F1925")],
    "regions": [{
        "code": "france", "nom": _("France"),
        "tmc": None, "tmc_note": _("Carte grise collection : coût selon la région (non relevé)"),
        "tc": Decimal("0"), "tc_periode": _("pas de taxe annuelle de circulation pour une voiture particulière"),
        "notes": [], "plaque_o_requise": False,
        "source": ("Service-public.fr – Véhicule de collection",
                   "https://www.service-public.gouv.fr/particuliers/vosdroits/F1925"),
    }],
}

REGLES["DE"] = {
    "nom_plaque": _("H-Kennzeichen"),
    "libelle_plaque": _("H-Kennzeichen : lettre H à la fin du numéro, ex. B-AB 123H"),
    "age_min": 30, "age_min_categorie_l": 30,
    "conditions": [
        _("Au moins 30 ans depuis la première immatriculation."),
        _("Expertise « Oldtimer-Gutachten » favorable (état d'origine, bon état de conservation)."),
        _("Contrôle technique (Hauptuntersuchung) valide."),
    ],
    "usages_interdits": [],
    "sources": [("Finanztip – Kfz-Steuer für Oldtimer", "https://www.finanztip.de/oldtimer-kfz-steuer/")],
    "regions": [{
        "code": "allemagne", "nom": _("Allemagne"),
        "tmc": None, "tmc_note": _("Pas de taxe d'immatriculation (frais administratifs seulement)"),
        "tc": Decimal("191.73"), "tc_periode": _("par an (voiture) ; moto : 46,02 €"),
        "notes": [_("Forfait réservé au H-Kennzeichen (§ 9 KraftStG).")], "plaque_o_requise": True,
        "source": ("Finanztip – Kfz-Steuer für Oldtimer", "https://www.finanztip.de/oldtimer-kfz-steuer/"),
    }],
}

REGLES["NL"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Pas de plaque particulière : exonération de taxe selon l'âge"),
    "age_min": 40, "age_min_categorie_l": 40,
    "conditions": [
        _("Exonération de la taxe de circulation (MRB) à 40 ans ou plus, première admission avant le 01/01/1988."),
        _("À partir du 01/01/2028 : seulement pour les véhicules d'avant 1988."),
    ],
    "usages_interdits": [],
    "sources": [("Belastingdienst – Vrijstelling MRB oldtimers",
                 "https://www.belastingdienst.nl/wps/wcm/connect/nl/auto-en-vervoer/content/hulpmiddel-motorrijtuigenbelasting-oldtimers")],
    "regions": [{
        "code": "pays_bas", "nom": _("Pays-Bas"),
        "tmc": None, "tmc_note": _("BPM : voir la source"),
        "tc": Decimal("0"), "tc_periode": _("exonération (40 ans ou plus, avant 1988)"),
        "notes": [], "plaque_o_requise": False,
        "source": ("Belastingdienst – Vrijstelling MRB oldtimers",
                   "https://www.belastingdienst.nl/wps/wcm/connect/nl/auto-en-vervoer/content/hulpmiddel-motorrijtuigenbelasting-oldtimers"),
    }],
}

REGLES["LU"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Mention « véhicule historique » sur le certificat d'immatriculation (plaque spécifique possible)"),
    "age_min": 30, "age_min_categorie_l": 30,
    "conditions": [
        _("Plus de 30 ans depuis la première mise en circulation."),
        _("Type de véhicule qui n'est plus produit."),
        _("Rapport d'expertise récent (service technique agréé ou SNCA)."),
    ],
    "usages_interdits": [],
    "sources": [("SNCA – Classification d'un véhicule historique",
                 "https://snca.public.lu/dam-assets/publications/agr/Flyer-classification-vehicule-historique.pdf")],
    "regions": [{
        "code": "luxembourg", "nom": _("Luxembourg"),
        "tmc": None, "tmc_note": _("Voir la source"),
        "tc": None, "tc_periode": _("taxe sur les véhicules routiers : montant non relevé"),
        "notes": [_("Contrôle technique ou taxe impayés : 4 ans de tolérance (au lieu de 2) avant réimmatriculation.")],
        "plaque_o_requise": False,
        "source": ("Guichet.lu – Réimmatriculation d'un véhicule",
                   "https://guichet.public.lu/fr/citoyens/transport/transports-individuels/vehicule-motorise/immatriculer-vehicule/reimmatriculation-vehicule.html"),
    }],
}

REGLES["GB"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Pas de plaque particulière : classe fiscale « historic » sur demande"),
    "age_min": 40, "age_min_categorie_l": 40,
    "conditions": [
        _("Taxe « historic » : véhicule construit avant le 01/01/1986 (à demander), plus de taxe à partir du 01/04/2026."),
        _("Pas de contrôle MOT au-delà de 40 ans, sans modification substantielle (châssis, carrosserie, essieux, moteur)."),
        _("Le véhicule doit rester en bon état de circulation."),
    ],
    "usages_interdits": [],
    "sources": [("GOV.UK – Historic (classic) vehicles", "https://www.gov.uk/historic-vehicles")],
    "regions": [{
        "code": "royaume_uni", "nom": _("Royaume-Uni"),
        "tmc": None, "tmc_note": _("Voir la source"),
        "tc": Decimal("0"), "tc_periode": _("classe « historic » : exonération (construit avant le 01/01/1986)"),
        "notes": [], "plaque_o_requise": False,
        "source": ("GOV.UK – Historic (classic) vehicles", "https://www.gov.uk/historic-vehicles"),
    }],
}

REGLES["IT"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Certificat de rilevanza storica (ASI, registres de marque) annoté sur la carte de circulation"),
    "age_min": 30, "age_min_categorie_l": 30,
    "conditions": [
        _("30 ans ou plus : exonération du bollo (selon la région ; forfait de circulation dans certaines régions)."),
        _("20 à 29 ans avec certificat de rilevanza storica annoté sur la carte de circulation : bollo réduit de 50 %."),
        _("Registres reconnus : ASI, Storico Lancia, Italiano Fiat, Italiano Alfa Romeo, Storico FMI."),
    ],
    "usages_interdits": [],
    "sources": [("MEF – Circolare auto storiche (14/06/2019)",
                 "https://finanze.regione.emilia-romagna.it/documenti-di-finanza/mef-circolare-auto-storiche-14-06-2019.pdf/@@download/file/MEF%20Circolare%20Auto%20storiche%20-%2014.06.2019.pdf")],
    "regions": [{
        "code": "italie", "nom": _("Italie"),
        "tmc": None, "tmc_note": _("Voir la source"),
        "tc": None, "tc_periode": _("bollo : exonération dès 30 ans, −50 % de 20 à 29 ans avec certificat ; montants selon la région"),
        "notes": [], "plaque_o_requise": False,
        "source": ("Regione Lombardia – Esenzione veicoli ultratrentennali",
                   "https://www.regione.lombardia.it/bollo-auto-e-tributi-regionali/tassa-automobilistica-bollo-auto/esenzione-per-veicoli-ultratrentennali-non-adibiti-ad-uso-professionale"),
    }],
}

REGLES["ES"] = {
    "nom_plaque": None,
    "libelle_plaque": _("Immatriculation « vehículo histórico » (DGT, Real Decreto 892/2024)"),
    "age_min": 30, "age_min_categorie_l": 30,
    "conditions": [
        _("Au moins 30 ans depuis la fabrication ou la première immatriculation."),
        _("État d'origine, type qui n'est plus produit."),
        _("Procédure abrégée (groupe A) : immatriculé en Espagne, ITV en vigueur."),
        _("Usage occasionnel : 96 jours par an au plus."),
    ],
    "usages_interdits": [],
    "sources": [("DGT – Vehículos históricos", "https://www.dgt.es/nuestros-servicios/tu-vehiculo/vehiculos-historicos/index.html")],
    "regions": [{
        "code": "espagne", "nom": _("Espagne"),
        "tmc": None, "tmc_note": _("Voir la source"),
        "tc": None, "tc_periode": _("impôt municipal (IVTM) : selon la commune (non relevé)"),
        "notes": [], "plaque_o_requise": False,
        "source": ("DGT – Nuevo Reglamento de Vehículos Históricos",
                   "https://www.dgt.es/comunicacion/noticias/20240923-nuevo-reglamento-de-vehiculos-historicos-mas-facil-mas-rapido/index.html"),
    }],
}

# États-Unis : par État (code de l'exemplaire, etat_us)
REGLES_US = {
    "CA": {
        "nom_plaque": _("Historical Vehicle plates"),
        "libelle_plaque": _("Californie : plaques « Historical Vehicle » (VC § 5004)"),
        "age_min": 25, "age_min_categorie_l": 25,
        "conditions": [
            _("Au moins 25 ans, construit après 1922, d'intérêt historique."),
            _("Plaques non personnalisables."),
        ],
        "usages_interdits": [
            _("Usage autre qu'expositions historiques, défilés, activités de clubs et usages non commerciaux semblables"),
        ],
        "sources": [("California DMV – Historical Vehicle license plates",
                     "https://dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/special-plates/historical-vehicle-and-horseless-carriage-license-plates/")],
        "regions": [{
            "code": "californie", "nom": _("Californie"),
            "tmc": Decimal("25"), "tmc_note": _("Première délivrance des plaques"),
            "tc": Decimal("2"), "tc_periode": _("par an – vehicle license fee (VLF) fixe"),
            "notes": [_("Montants applicables avec les plaques Historical Vehicle.")], "plaque_o_requise": False, "devise": "$",
            "source": ("California DMV – Historical Vehicle license plates",
                       "https://dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/special-plates/historical-vehicle-and-horseless-carriage-license-plates/"),
        }],
    },
}
def _us(code, nom, nom_plaque, libelle, age, conditions, usages, tmc, tmc_note, tc, tc_periode, source, notes=()):
    return {
        "nom_plaque": nom_plaque, "libelle_plaque": libelle, "age_min": age, "age_min_categorie_l": age,
        "conditions": list(conditions), "usages_interdits": list(usages), "sources": [source],
        "regions": [{"code": code, "nom": nom, "tmc": tmc, "tmc_note": tmc_note, "tc": tc, "tc_periode": tc_periode,
                     "notes": list(notes), "plaque_o_requise": False, "devise": "$", "source": source}],
    }


REGLES_US["TX"] = _us(
    "texas", _("Texas"), _("Antique plates"), _("Texas : plaque « Antique Auto / Truck / Motorcycle » (Transp. Code § 504.502)"), 25,
    [_("Au moins 25 ans (voiture, camion, moto, bus), objet de collection."), _("Plaque délivrée pour une période de 5 ans.")],
    [_("Usage autre qu'expositions, activités de clubs, défilés et autres manifestations d'intérêt public")],
    Decimal("50"), _("Période de 5 ans (40 $ si construit avant 1921)"),
    Decimal("10"), _("par année restante de la période de 5 ans (8 $ avant 1921)"),
    ("TxDMV – Application for Antique License Plates (VTR-54)", "https://www.txdmv.gov/sites/default/files/form_files/VTR-54.pdf"),
    notes=[_("Montants applicables avec les plaques Antique.")])

REGLES_US["FL"] = _us(
    "floride", _("Floride"), _("Antique plates"), _("Floride : plaque « Antique » (F.S. § 320.086)"), 30,
    [_("Véhicule historique de 30 ans ou plus : plaque Antique permanente, sans renouvellement."),
     _("Véhicule d'usage privé de 30 ans ou plus (année modèle après 1945) : plaque Antique ordinaire.")],
    [_("Plaque permanente : usage autre qu'expositions, défilés ou présentations publiques")],
    None, _("Voir la source"), None, _("montants non relevés"),
    ("FLHSMV – Formulaire 83045 (Horseless Carriage / Antique)", "https://www.flhsmv.gov/pdf/forms/83045.pdf"))

REGLES_US["NY"] = _us(
    "new_york", _("New York"), _("Historical plates"), _("New York : plaques « Historical » commençant ou finissant par HX (voitures) ou HM (motos)"), 26,
    [_("Construit plus de 25 ans avant l'année civile en cours."),
     _("Utilisé seulement comme objet de collection ou d'exposition.")],
    [_("Trajets quotidiens")],
    Decimal("53.75"), _("Si le véhicule n'est pas encore immatriculé à votre nom (28,75 $ s'il l'est)"),
    Decimal("28.75"), _("par an ; + 25 $ par an dans les comtés du district MCTD"),
    ("NY DMV – Historical and Vintage Plates", "https://dmv.ny.gov/plates/historical-and-vintage-plates"),
    notes=[_("Plaques personnalisées : plus cher (voir la source).")])

REGLES_US["PA"] = _us(
    "pennsylvanie", _("Pennsylvanie"), _("Antique plates"), _("Pennsylvanie : plaque « Antique Vehicle » (75 Pa.C.S. § 1340)"), 26,
    [_("Construit plus de 25 ans avant l'année en cours, conforme aux spécifications du constructeur (pas une réplique)."),
     _("Plaque valable tant que le propriétaire ne change pas."),
     _("Un autre véhicule doit être immatriculé normalement pour les déplacements personnels.")],
    [_("Usage hors des conditions de l'article 1340 (voir la source)")],
    Decimal("75"), _("Immatriculation antique (une fois)"),
    Decimal("0"), _("pas de redevance annuelle"),
    ("PennDOT – Antique, Classic Vehicles and Vintage Plates", "https://www.dmv.pa.gov/VEHICLE-SERVICES/Title-Registration/Documents/fs-ant.pdf"),
    notes=[_("Plaque d'époque (vintage) : 75 $ en plus.")])

REGLES_US["IL"] = _us(
    "illinois", _("Illinois"), _("Antique plates"), _("Illinois : plaques « Antique » ou « Expanded-use antique » (625 ILCS 5/3-804.01)"), 26,
    [_("Véhicule de plus de 25 ans, ou réplique fidèle."),
     _("« Expanded-use antique » : immatriculation à usage élargi possible.")],
    [], None, _("Voir la source"), None, _("montants non relevés"),
    ("Illinois General Assembly – 625 ILCS 5/3-804.01", "https://lrb.ilga.gov/legislation/ilcs/documents/062500050K3-804.01.htm"))

USAGE_CLUBS = _("Usage autre que clubs, expositions, circuits, défilés et activités semblables")

REGLES_US["OH"] = _us(
    "ohio", _("Ohio"), _("Historical Vehicle plates"), _("Ohio : plaques « Historical Vehicle – Ohio » (ORC 4503.181)"), 25,
    [_("Au moins 25 ans, seulement objet de collection."), _("Trajets vers le lieu d'entretien autorisés."),
     _("Plaques valables sans renouvellement tant que le véhicule existe.")],
    [USAGE_CLUBS], Decimal("10"), _("Au lieu de la taxe annuelle"), Decimal("0"), _("pas de renouvellement"),
    ("Ohio BMV – Historical / Replica plates", "https://www.bmv.ohio.gov/vr-sp-geninfo.aspx"))

REGLES_US["GA"] = _us(
    "georgie", _("Géorgie"), _("Hobby Antique plates"), _("Géorgie : plaques « Hobby Antique » (O.C.G.A. 40-2-77)"), 26,
    [_("Plus de 25 ans, ou véhicule construit pour ressembler à un véhicule ancien ou historique."),
     _("Plaques d'époque authentiques acceptées jusqu'à l'année modèle 1989.")],
    [], None, _("Voir la source"), None, _("montants non relevés"),
    ("Georgia DOR – Authentic Historical License Plate", "https://dor.georgia.gov/authentic-historical-license-plate-registration"))

REGLES_US["NC"] = _us(
    "caroline_du_nord", _("Caroline du Nord"), _("Antique plates"), _("Caroline du Nord : plaques « Antique » (NCDMV)"), 30,
    [_("Construit il y a au moins 30 ans."),
     _("Avec plaque Antique : exempté des contrôles annuels de sécurité et d'émissions.")],
    [_("Usage principal autre qu'expositions, clubs, défilés et manifestations d'intérêt public")],
    None, _("Voir la source"), None, _("montants non relevés (taxe foncière du comté)"),
    ("NCDMV – Vehicle types (Antique vehicles)", "https://www.ncdot.gov/dmv/title-registration/vehicle/Pages/vehicle-types.aspx"))

REGLES_US["MI"] = _us(
    "michigan", _("Michigan"), _("Historical plates"), _("Michigan : plaques « Historical Vehicle – Michigan » (MCL 257.803a)"), 26,
    [_("Au moins 26 ans (année modèle soustraite de l'année en cours), seulement objet de collection.")],
    [_("Usage autre que clubs historiques, défilés et salons automobiles")],
    Decimal("30"), _("Plaque Historical (35 $ pour une plaque authentique d'époque)"), None, _("voir la source"),
    ("Michigan SOS – Historical and authentic plates", "https://www.michigan.gov/sos/all-services/historical-authentic-plates"))

REGLES_US["NJ"] = _us(
    "new_jersey", _("New Jersey"), _("Historic plates"), _("New Jersey : plaques « Historic » (MVC, formulaire SP-121)"), 25,
    [_("Au moins 25 ans, état d'origine du constructeur."),
     _("Exempté de contrôle technique."), _("Assurance minimale obligatoire de l'État.")],
    [_("Usage autre qu'expositions et usages éducatifs")],
    Decimal("44"), _("Plaques Historic standard"), Decimal("0"), _("renouvellement tous les 3 ans, sans frais"),
    ("NJ MVC – Historic and Street Rod", "https://www.nj.gov/mvc/vehicles/historic.htm"))

REGLES_US["VA"] = _us(
    "virginie", _("Virginie"), _("Antique plates"), _("Virginie : plaques « Antique » (Code § 46.2-730)"), 26,
    [_("Année modèle d'au moins 25 ans avant le 1er janvier de l'année en cours."),
     _("Un autre véhicule sans plaque Antique doit servir aux déplacements quotidiens."),
     _("Plaques valables tant que le titre reste au nom du propriétaire.")],
    [_("Usage autre que clubs, expositions, circuits, défilés, essais, entretien et balades occasionnelles à 250 miles au plus du domicile")],
    Decimal("50"), _("Une seule fois"), Decimal("0"), _("pas de redevance annuelle"),
    ("Virginia DMV – Antique and Vintage License Plates", "https://www.dmv.virginia.gov/vehicles/registration/antique"))

REGLES_US["WA"] = _us(
    "washington", _("Washington"), _("Collector Vehicle plates"), _("Washington : plaques « Collector Vehicle » (RCW 46.18.220)"), 30,
    [_("Au moins 30 ans, en état de rouler, immatriculation à jour."),
     _("Plaques valables pour la vie du véhicule.")],
    [_("Transport régulier, usage commercial ou transport de charge ; autorisé : clubs, expositions, circuits, défilés, conduite occasionnelle")],
    Decimal("35"), _("Immatriculation Collector Vehicle"), None, _("voir la source"),
    ("Washington DOL – Collector Vehicle plates", "https://dol.wa.gov/vehicles-and-boats/license-plates/get-custom-plates/special-design-plates/collector-vehicle"))

REGLES_US["AZ"] = _us(
    "arizona", _("Arizona"), _("Historic Vehicle plates"), _("Arizona : plaques « Historic Vehicle » (A.R.S. § 28-2484)"), 25,
    [_("Année modèle d'au moins 25 ans, ou véhicule reconstruit gardant sa carrosserie d'origine.")],
    [], None, _("Voir la source"), None, _("montants non relevés"),
    ("Arizona Legislature – A.R.S. § 28-2484", "https://www.azleg.gov/ars/28/02484.htm"))

REGLES_US["MA"] = _us(
    "massachusetts", _("Massachusetts"), _("Antique plates"), _("Massachusetts : plaques « Antique » (RMV)"), 26,
    [_("Plus de 25 ans."), _("Plaque d'année de fabrication possible jusqu'à l'année modèle 1978.")],
    [_("Usage autre qu'expositions, clubs, défilés et autres manifestations d'intérêt public")],
    None, _("Voir la source"), None, _("montants non relevés"),
    ("Mass.gov – Application for an Antique Motor Vehicle Plate",
     "https://www.mass.gov/doc/application-for-an-antique-motor-vehicle-plate-or-year-of-manufacture-registration-plate/download"))

REGLES_US["TN"] = _us(
    "tennessee", _("Tennessee"), _("Antique plates"), _("Tennessee : plaques « Antique Auto » (T.C.A. § 55-4-111)"), 26,
    [_("Plus de 25 ans, moteur et carrosserie non modifiés."),
     _("Transport général autorisé seulement le samedi, le dimanche et les jours fériés fédéraux.")],
    [_("Transport général en semaine (hors jours fériés fédéraux)")],
    Decimal("32.75"), _("Immatriculation (+ frais du comté)"), None, _("voir la source"),
    ("Tennessee DOR – Certification for Antique Vehicle Registration",
     "https://www.tn.gov/content/dam/tn/revenue/documents/forms/titlereg/f1312901Fill-in.pdf"),
    notes=[_("Infraction : exclusion du programme Antique pendant 5 ans.")])

REGLES_US["IN"] = _us(
    "indiana", _("Indiana"), _("Historic plates"), _("Indiana : plaque « Historic » (IC 9-18.5-34)"), 25,
    [_("Au moins 25 ans."), _("Immatriculation « collector » à tarif réduit possible (conditions supplémentaires).")],
    [], Decimal("0"), _("Pas de frais pour la plaque Historic"), None,
    _("frais d'immatriculation et taxes d'accise habituels"),
    ("Indiana BMV – Historic vehicle and authentic model year plates",
     "https://www.in.gov/bmv/registration-plates/vehicle-registrations/historic-vehicle-and-authentic-model-year-license-plates"))

REGLES_US["MO"] = _us(
    "missouri", _("Missouri"), _("Historic plates"), _("Missouri : plaques « Historic » (RSMo § 301.131)"), 25,
    [_("25 ans ou plus, seulement objet de collection, exposition et éducation."),
     _("Immatriculation permanente, non transférable."),
     _("Trajets vers la réparation jusqu'à 100 miles, et jusqu'à 1 000 miles par an pour un usage personnel (carnet de bord)."),],
    [_("Usage au-delà des limites de kilométrage (hors manifestations d'autos anciennes)")],
    None, _("Voir la source"), Decimal("0"), _("immatriculation permanente"),
    ("Missouri DOR – Historic license plates", "https://dor.mo.gov/motor-vehicle/historic-plates.html"))

REGLES_US["MD"] = _us(
    "maryland", _("Maryland"), _("Historic plates"), _("Maryland : immatriculation « Historic » (classe L)"), 27,
    [_("Depuis le 01/07/2025 : année modèle 1999 ou avant (au lieu de « 20 ans »)."),
     _("Pas modifié de façon importante par rapport à l'origine.")],
    [_("Trajets quotidiens")],
    None, _("Plus de 60 ans : 50 $ une seule fois"), Decimal("55.50"), _("immatriculation classe L (MVA)"),
    ("Maryland MVA – Fees", "https://mva.maryland.gov/about-mva/Pages/fees.aspx"))

REGLES_US["WI"] = _us(
    "wisconsin", _("Wisconsin"), _("Collector plates"), _("Wisconsin : plaques « Collector » (s.341.266)"), 20,
    [_("Au moins 20 ans, carrosserie non modifiée (sinon plaques Hobbyist)."),
     _("Un autre véhicule immatriculé au Wisconsin doit servir au transport régulier."),
     _("Plaques sans expiration tant que vous êtes propriétaire.")],
    [_("Transport régulier")],
    Decimal("50"), _("Une fois, + deux fois la redevance annuelle du type de véhicule"), Decimal("0"), _("sans expiration"),
    ("WisDOT – Collector license plates", "https://wisconsindot.gov/Pages/dmv/vehicles/title-plates/collector-plates.aspx"))

REGLES_US["CO"] = _us(
    "colorado", _("Colorado"), _("Collector plates"), _("Colorado : plaques « Collector » (C.R.S. 42-12-401)"), 32,
    [_("Collector's item : année modèle d'au moins 32 ans (formulaire DR 2839)."),
     _("Immatriculation pour 5 ans."),
     _("1975 et avant : pas de contrôle d'émissions ; 1976 et après : contrôle tous les 5 ans.")],
    [], None, _("Voir la source"), None, _("montants non relevés"),
    ("Colorado DMV – Gas emissions requirements", "https://dmv.colorado.gov/gas-emissions-requirements"))

REGLES_US["MN"] = _us(
    "minnesota", _("Minnesota"), _("Collector plates"), _("Minnesota : plaques « Collector » (Minn. Stat. 168.10)"), 20,
    [_("Au moins 20 années modèle, construit après 1935 (Pioneer : avant 1936 ; Classic : 1925-1948)."),
     _("Pas de limite de kilométrage ; immatriculation sans expiration."),
     _("Taxe forfaitaire de 150 $ au lieu de la taxe de vente ; 25 $ de taxe d'immatriculation une fois.")],
    [_("Transport général (trajets vers les manifestations autorisés)")],
    Decimal("13.50"), _("Une plaque (15,50 $ pour deux)"), Decimal("0"), _("immatriculation sans expiration"),
    ("Minnesota DVS – Collector class plates",
     "https://dps.mn.gov/divisions/dvs/vehicle/license-plates/specialized-license-plates/collector-class-classic-street-rod-pioneer-and-classic-motorcycle-specialized-license-plates"))

REGLES_US["SC"] = _us(
    "caroline-du-sud", _("Caroline du Sud"), _("Antique plates"), _("Caroline du Sud : plaques « Antique » (SCDMV, MV-95B)"), 25,
    [_("Au moins 25 ans."),
     _("Titre marqué « Antique » à demander (15 $)."),
     _("Plaque Year of Manufacture possible dès 30 ans, utilisable comme plaque normale.")],
    [_("Transport général (seulement clubs, expositions, tournées, défilés)")],
    Decimal("10"), _("Plaque valable tant que vous êtes propriétaire"), Decimal("0"), _("sans renouvellement"),
    ("SCDMV – Antique plates", "https://dmv.sc.gov/vehicle-owners/registration/license-plates/antique-plates"),
    notes=[_("Rendre la plaque à la vente ou à la destruction du véhicule.")])

REGLES_US["AL"] = _us(
    "alabama", _("Alabama"), _("Vintage Vehicle plates"), _("Alabama : plaques « Vintage Vehicle » (Code § 40-12-290)"), 31,
    [_("Plus de 30 ans."),
     _("Carrosserie, châssis, moteur et boîte d'origine ou équivalents."),
     _("Possédé et utilisé principalement comme objet de collection.")],
    [_("Usage autre que clubs, expositions, tournées et défilés")],
    Decimal("10"), _("Plaques permanentes"), Decimal("0"), _("immatriculation permanente"),
    ("Alabama DOR – Application for Vintage Vehicle License Plates (MVR 40-12-290)",
     "https://www.revenue.alabama.gov/wp-content/uploads/2021/10/MVR4012290.pdf"),
    notes=[_("Sans plaque Vintage, un véhicule de plus de 30 ans reste soumis à la taxe ad valorem."),
           _("Abus : frais et taxes habituels dus et perte du droit à la plaque pendant 3 ans.")])

REGLES_US["LA"] = _us(
    "louisiane", _("Louisiane"), _("Antique plates"), _("Louisiane : plaques « Antique » (R.S. 47:463.8)"), 35,
    [_("Au moins 35 ans."),
     _("Pas modifié de façon importante par rapport à l'origine (déclaration DPSMV 1911 ou carte de club).")],
    [_("Usage autre qu'expositions, clubs, défilés, essais, entretien et remisage")],
    Decimal("36.50"), _("25 $ de plaque + 8 $ de traitement + 3,50 $ de frais administratifs, une fois"),
    Decimal("0"), _("plaque à vie"),
    ("Louisiana OMV – Policy 1.00 Antique License Plates", "https://public.powerdms.com/ladpsc/documents/370968"),
    notes=[_("Avec l'exonération de taxe de vente (ventes depuis le 01/07/2025) : plaque à 1 000 $, transfert 1 000 $.")])

REGLES_US["KY"] = _us(
    "kentucky", _("Kentucky"), _("Historic Motor Vehicle"), _("Kentucky : plaques « Historic Motor Vehicle » (KRS 186.043)"), 25,
    [_("Au moins 25 ans."),
     _("Plaque authentique du Kentucky de 25 ans ou plus possible, si la plaque Historic est gardée à bord.")],
    [_("Transport général (seulement expositions, défilés, tournées et usages spéciaux)")],
    Decimal("56"), _("Deux plaques, une fois (frais du comté compris)"), Decimal("0"), _("sans renouvellement"),
    ("Kentucky Acts 2024, ch. 95 (KRS 186.162)", "https://apps.legislature.ky.gov/law/acts/24RS/documents/0095.pdf"),
    notes=[_("Valable tant que le véhicule existe ; transférée au nouveau propriétaire à la vente.")])

REGLES_US["OR"] = _us(
    "oregon", _("Oregon"), _("Special Interest plates"), _("Oregon : immatriculation « Special Interest » (ORS 805.020)"), 25,
    [_("Au moins 25 ans, entretenu comme objet de collection."),
     _("Antique (ORS 805.010) : plus vieux que la moitié des années écoulées depuis 1900."),
     _("Formulaire Antique/Special Interest Vehicle Certification (735-6577).")],
    [_("Usage au-delà des limites de l'ORS 805.030 (infraction de classe D)")],
    Decimal("100"), _("Immatriculation permanente (Antique : même montant)"), Decimal("0"), _("immatriculation permanente"),
    ("Oregon DMV – Title and Registration Handbook, Chapter M: Fees", "https://www.oregon.gov/ODOT/DMV/docs/Chapter_M.pdf"),
    notes=[_("Exonéré des frais d'immatriculation du comté.")])

REGLES_US["OK"] = _us(
    "oklahoma", _("Oklahoma"), _("Antique or Classic plates"), _("Oklahoma : plaques « Antique or Classic » (47 O.S. § 1135.1)"), 25,
    [_("Au moins 25 ans d'après la date de fabrication."),
     _("Immatriculation pour 1 an ou pour 10 ans.")],
    [_("Usage autre qu'historique ou d'exposition (plaque normale obligatoire)")],
    Decimal("20.50"), _("1 an (87,50 $ pour 10 ans)"), Decimal("20.50"), _("par an"),
    ("Service Oklahoma – Form 763 Classic Vehicle Plate",
     "https://oklahoma.gov/content/dam/service-oklahoma/Documents/mv-forms/license-plate/763%20Classic%20Vehicle%20Plate.pdf"))

REGLES_US["CT"] = _us(
    "connecticut", _("Connecticut"), _("Early American plates"), _("Connecticut : plaques « Early American » (immatriculation classic)"), 20,
    [_("Au moins 20 ans, conservé pour son intérêt historique."),
     _("Pas modifié par rapport aux spécifications du constructeur.")],
    [],
    Decimal("120"), _("Immatriculation classic + 7 $ plaque, 10 $ administratif, 15 $ gaz à effet de serre, 15 $ Clean Air Act"),
    None, _("période non indiquée par la DMV"),
    ("Connecticut DMV – Fees", "https://portal.ct.gov/dmv/resources/dmv-fees"),
    notes=[_("Pas de titre de propriété exigé pour les véhicules de plus de 20 années modèle.")])

REGLES_US["UT"] = _us(
    "utah", _("Utah"), _("Vintage Vehicle"), _("Utah : immatriculation « Vintage Vehicle »"), 30,
    [_("Au moins 30 ans, principalement objet de collection."),
     _("Année modèle 1982 ou avant : 40 $ une fois, sans renouvellement ; 1983 ou après : 45 $ par an.")],
    [_("Transport général quotidien (transport occasionnel autorisé)")],
    Decimal("40"), _("Année modèle 1982 ou avant, une fois"), None, _("1983 ou après : 45 $ par an"),
    ("Utah DMV – Vintage Vehicle", "https://dmv.utah.gov/plates/vintagevehicle"),
    notes=[_("La plaque Vintage n'est plus fabriquée depuis le 01/07/2025 ; les plaques existantes restent valables.")])

REGLES_US["IA"] = _us(
    "iowa", _("Iowa"), _("Antique plates"), _("Iowa : immatriculation « Antique » (Code 321.115)"), 25,
    [_("Au moins 25 ans."),
     _("Plaques d'année modèle possibles si les plaques actuelles et la carte grise restent à bord.")],
    [],
    None, _("Redevance annuelle habituelle (sections 321.113, 321.122 ou 321.124)"), None, _("par an"),
    ("Iowa Code 2026 – § 321.115", "https://www.legis.iowa.gov/docs/code/2026/321.115.pdf"),
    notes=[_("Camions, tracteurs et camping-cars : option « usage limité » réservée aux expositions et à l'éducation.")])

REGLES_US["NV"] = _us(
    "nevada", _("Nevada"), _("Classic Vehicle plates"), _("Nevada : plaques « Classic Vehicle » (NRS 482.381)"), 25,
    [_("Au moins 25 ans, non personnalisé (Old Timer : plus de 40 ans)."),
     _("Assurance spécifique véhicule de collection obligatoire."),
     _("5 000 miles par an au plus.")],
    [_("Transport général et usage commercial (seulement clubs, expositions, tournées, défilés, entretien)")],
    Decimal("36"), _("Plaque, en plus de l'immatriculation habituelle"), Decimal("10"), _("par an, en plus de l'immatriculation habituelle"),
    ("Nevada DMV – Classic Vehicle Plates", "https://dmv.nv.gov/platesclassic.htm"))

REGLES_US["AR"] = _us(
    "arkansas", _("Arkansas"), _("Antique Vehicle plates"), _("Arkansas : plaques « Antique Vehicle » (DFA)"), 30,
    [_("Au moins 30 ans, essentiellement conforme aux spécifications d'origine."),
     _("Modifications d'époque ou de sécurité tolérées (freins, phares, ceintures)."),
     _("Affidavit for Antique Vehicle à remplir.")],
    [],
    None, _("Montant non publié par la DFA"), None, _("non indiqué"),
    ("Arkansas DFA – Antique Vehicle License Plate",
     "https://dfa.arkansas.gov/specialty-plates/details/antique-vehicle-license-plate-current"))

REGLES_US["MS"] = _us(
    "mississippi", _("Mississippi"), _("Antique Car plates"), _("Mississippi : plaques « Antique Car » (§ 27-19-47)"), 26,
    [_("Fabriqué il y a plus de 25 ans.")],
    [],
    Decimal("28"), _("Une fois"), Decimal("0"), _("sans renouvellement"),
    ("Mississippi DOR – Special Tag Fee Distribution",
     "https://www.dor.ms.gov/motor-vehicle/available-license-plates/special-tag-fee-distribution"),
    notes=[_("Exonéré des taxes ad valorem de l'État, du comté et de la commune.")])

REGLES_US["KS"] = _us(
    "kansas", _("Kansas"), _("Antique plates"), _("Kansas : plaques « Antique » (K.S.A. 8-172)"), 35,
    [_("Au moins 35 années modèle."),
     _("Pas modifié par rapport au modèle d'origine, sauf éléments de sécurité (street rods et hot rods exclus)."),
     _("Titre « antique » au Kansas au nom du demandeur.")],
    [],
    Decimal("40"), _("Immatriculation à vie, une fois"), Decimal("0"), _("sans renouvellement tant que le propriétaire d'origine garde le véhicule"),
    ("Kansas Department of Revenue – Antique Plates", "https://ksrevenue.gov/dov-antique.html"),
    notes=[_("Taxe foncière annuelle payée à part au comté.")])

REGLES_US["NM"] = _us(
    "nouveau-mexique", _("Nouveau-Mexique"), _("Horseless Carriage"), _("Nouveau-Mexique : plaque « Horseless Carriage » (NMSA 66-3-27)"), 35,
    [_("Au moins 35 ans, en état d'origine ou restauré."),
     _("Plaque d'année de fabrication possible dès 30 ans (27 $ une fois).")],
    [],
    Decimal("14.50"), _("Plaque, en plus de l'immatriculation habituelle"), Decimal("9.50"), _("tous les 5 ans"),
    ("New Mexico MVD – Historical Plates and Vintage Plates", "https://www.mvd.newmexico.gov/historical-plates-and-vintage-plates/"),
    notes=[_("La plaque reste avec le véhicule en cas de vente.")])

REGLES_US["NE"] = _us(
    "nebraska", _("Nebraska"), _("Historical plates"), _("Nebraska : plaques « Historical » (Neb. Rev. Stat. 60-3,130)"), 30,
    [_("Au moins 30 ans."),
     _("Posséder au moins un autre véhicule immatriculé.")],
    [],
    Decimal("72.20"), _("Premier véhicule historique (10 $ de moins pour les suivants ; Vintage : 89 $)"), None, _("non indiqué"),
    ("Nebraska DMV – Historical Plates", "https://dmv.nebraska.gov/node/307"))

REGLES_US["ID"] = _us(
    "idaho", _("Idaho"), _("Idaho Classic plates"), _("Idaho : plaques « Idaho Classic » (I.C. 49-406A)"), 30,
    [_("Au moins 30 ans, entretenu à l'identique avec des pièces de type d'origine."),
     _("Old Timer (I.C. 49-406) : fabriqué avant le 01/01/1943.")],
    [_("Transport habituel et usage commercial (seulement expositions, défilés, tournées, clubs, entretien)")],
    Decimal("25"), _("Frais de programme initiaux, + frais de plaque"), Decimal("0"), _("immatriculation normale exigée pour un usage habituel"),
    ("Idaho Code § 49-406A", "https://legislature.idaho.gov/statutesrules/idstat/Title49/T49CH4/SECT49-406A"))

REGLES_US["WV"] = _us(
    "virginie-occidentale", _("Virginie-Occidentale"), _("Antique Vehicle plates"), _("Virginie-Occidentale : plaques « Antique Vehicle » (Code 17A-10-3a)"), 26,
    [_("Plus de 25 ans, possédé uniquement comme objet de collection."),
     _("Plaques de l'année modèle : usage de transport général possible.")],
    [_("Transport général (plaque Antique à usage restreint)")],
    Decimal("35"), _("Plaque Antique, usage restreint, valable 10 ans"), Decimal("2"), _("par an (immatriculation)"),
    ("West Virginia DMV – Antique Vehicle special plate", "https://dmv.wv.gov/node/427"),
    notes=[_("Classic (plus de 25 ans, transport général) : immatriculation normale.")])

REGLES_US["HI"] = _us(
    "hawai", _("Hawaï"), _("Horseless Carriage"), _("Hawaï : plaque « Horseless Carriage » (HRS 249-9)"), 35,
    [_("Au moins 35 ans depuis la fabrication."),
     _("Conforme à l'usine ou restauré à l'identique, sans modification."),
     _("Certificat « antique » délivré par le service de contrôle du comté.")],
    [],
    Decimal("10"), _("Plaque permanente, une fois"), None, _("taxe de comté selon le poids"),
    ("Hawaii Revised Statutes § 249-9",
     "https://data.capitol.hawaii.gov/hrscurrent/Vol04_Ch0201-0257/HRS0249/HRS_0249-0009.htm"))

REGLES_US["NH"] = _us(
    "new-hampshire", _("New Hampshire"), _("Antique plates"), _("New Hampshire : plaques « Antique » (RSA 259:4)"), 26,
    [_("Plus de 25 ans."),
     _("D'origine ou restauré à l'état d'origine ou mieux, pas d'usage quotidien.")],
    [_("Usage commercial et quotidien (seulement expositions, clubs, défilés)")],
    None, _("Frais de la commune en plus"), Decimal("16"), _("immatriculation d'État (RSA 261:141)"),
    ("New Hampshire RSA 259:4", "https://gc.nh.gov/rsa/html/XXI/259/259-4.htm"))

REGLES_US["ME"] = _us(
    "maine", _("Maine"), _("Antique Auto plates"), _("Maine : plaques « Antique Auto » (29-A MRSA § 457)"), 26,
    [_("Plus de 25 ans, année modèle 1916 ou après."),
     _("Moteur d'époque ou aux spécifications d'origine ; ni reconstruit ni modifié.")],
    [_("Mode de transport principal (seulement expositions, clubs, défilés)")],
    Decimal("30"), _("Immatriculation, + taxe d'accise municipale"), None, _("période non indiquée"),
    ("Maine BMV – Register an Antique Auto or Motorcycle",
     "https://www.maine.gov/sos/bmv/vehicles/register-an-antique-auto-or-motorcycle"))

REGLES_US["MT"] = _us(
    "montana", _("Montana"), _("Vintage plates"), _("Montana : plaques « Vintage » (MCA 61-3-411)"), 31,
    [_("Plus de 30 ans, fabriqué en 1934 ou après (Pioneer : 1933 ou avant)."),
     _("Possédé et utilisé uniquement comme objet de collection.")],
    [_("Transport général (General Transportation Collector's Item dès 25 ans)")],
    Decimal("87.50"), _("Immatriculation permanente (véhicule léger de 11 ans ou plus)"), Decimal("0"), _("sans renouvellement tant que le propriétaire ne change pas"),
    ("Montana MVD – FAQ (permanent registration)", "https://mvdmt.gov/faq/"))

REGLES_US["RI"] = _us(
    "rhode-island", _("Rhode Island"), _("Antique plates"), _("Rhode Island : plaques « Antique »"), 25,
    [_("Au moins 25 ans, véhicule authentique."),
     _("Pas le véhicule principal du propriétaire ; usage d'agrément."),
     _("Affidavit Antique ; renouvellement tous les 2 ans en mai.")],
    [_("Usage hors expositions, clubs et défilés sans contrôle technique complet")],
    None, _("Montant non indiqué par la DMV"), None, _("tous les 2 ans"),
    ("Rhode Island DMV – License plate types", "https://dmv.ri.gov/registrations-plates-titles/license-plates/plate-types"))

REGLES_US["DE"] = _us(
    "delaware", _("Delaware"), _("Antique Motor Vehicle plates"), _("Delaware : plaques « Antique Motor Vehicle » (21 Del.C. § 2196)"), 26,
    [_("Fabriqué il y a plus de 25 ans, pas une reproduction."),
     _("Entretenu ou restauré selon les spécifications du constructeur.")],
    [],
    Decimal("25"), _("Plaque, une fois, + immatriculation habituelle"), None, _("immatriculation habituelle à chaque renouvellement"),
    ("Delaware Code, Title 21, § 2196", "https://delcode.delaware.gov/title21/c021/sc07/index.html"))

REGLES_US["SD"] = _us(
    "dakota-du-sud", _("Dakota du Sud"), _("Historical plates"), _("Dakota du Sud : plaques « Historical » (SDCL 32-5-77)"), 31,
    [_("Plus de 30 ans."),
     _("Plaques d'origine de l'année modèle possibles (10 $).")],
    [_("Usage hors occasions spéciales (expositions, défilés, tournées)")],
    Decimal("10"), _("Plaques permanentes, une fois"), Decimal("0"), _("permanentes pour la vie du véhicule"),
    ("South Dakota DOR – Historic Vehicles", "https://dor.sd.gov/individuals/motor-vehicle/historic-vehicles/"))

REGLES_US["ND"] = _us(
    "dakota-du-nord", _("Dakota du Nord"), _("Antique plates"), _("Dakota du Nord : plaques « Antique » (NDCC 39-04-10.4)"), 40,
    [_("Au moins 40 ans (Collector : dès 25 ans, avec affidavit)."),
     _("Pas d'usage dans les activités d'une entreprise ou d'une exploitation agricole.")],
    [_("Activités professionnelles ou agricoles courantes")],
    Decimal("10"), _("Immatriculation permanente, une fois"), Decimal("0"), _("sans renouvellement"),
    ("North Dakota Century Code § 39-04-10.4", "https://codes.findlaw.com/nd/title-39-motor-vehicles/nd-cent-code-sect-39-04-10-4/"))

REGLES_US["AK"] = _us(
    "alaska", _("Alaska"), _("Historic Vehicle plates"), _("Alaska : plaques « Historic Vehicle » (AS 28.10.181)"), 30,
    [_("Au moins 30 ans, conduit surtout pour des expositions historiques."),
     _("Plaques de l'année de fabrication possibles.")],
    [],
    Decimal("10"), _("Immatriculation initiale"), Decimal("0"), _("sans renouvellement annuel"),
    ("Alaska DMV – Historic & Collector Vehicle Plates", "https://dmv.alaska.gov/vehicle-services/historic-collector-vehicle-plates"))

REGLES_US["VT"] = _us(
    "vermont", _("Vermont"), _("Antique Car plates"), _("Vermont : immatriculation « Antique/Exhibition » (règle 27)"), 25,
    [_("Au moins 25 ans."),
     _("Contrôle de sécurité annuel, pas de contrôle d'émissions ; une seule plaque.")],
    [_("Usage hors expositions (usage limité)")],
    None, _("Immatriculation à usage limité"), Decimal("28"), _("par an (56 $ pour 2 ans)"),
    ("Vermont DMV – Registration Fees", "https://dmv.vermont.gov/registrations/fees"))

REGLES_US["WY"] = _us(
    "wyoming", _("Wyoming"), _("Pioneer plates"), _("Wyoming : plaques « Pioneer »"), 25,
    [_("Au moins 25 ans."),
     _("Propriétaire résidant au Wyoming depuis au moins 1 an.")],
    [_("Transport général (seulement clubs, défilés, expositions, tournées)")],
    Decimal("10"), _("Plaque (formulaire MV-146)"), None, _("non indiqué"),
    ("WYDOT – Pioneer Plates", "https://dot.state.wy.us/home/titles_plates_registration/specialty_plates/Pioneer_Plates.html"))

REGLES["BE"]["nom_plaque"] = _("Plaque O")

_PAYS = {"belgique": "BE", "france": "FR", "allemagne": "DE", "pays-bas": "NL", "luxembourg": "LU",
         "royaume-uni": "GB", "uk": "GB", "italie": "IT", "espagne": "ES", "états-unis": "US", "etats-unis": "US",
         "usa": "US"}
_DE_PLAQUE_H = re.compile(r"^[A-ZÄÖÜ]{1,3}[A-Z]{1,2}\d{1,4}H$")


def _compact(numero):
    return re.sub(r"[\s.\-·_]", "", (numero or "").upper())


def code_pays(pays):
    return _PAYS.get((pays or "").strip().lower(), (pays or "").strip().upper()[:2])


# Formats de plaques historiques reconnaissables au numéro (sources officielles) :
#   BE  plaque O : O-ABC-123 (ou 1-OAB-123)                         -> True / False
#   DE  H-Kennzeichen : lettres du district, lettres, 1-4 chiffres + H -> True / False
#   NL  historisch kenteken (RDW) : 2 × 2 chiffres + 1 groupe de 2 lettres (sidecodes 1-3),
#       seul format admis pour les plaques bleues des véhicules d'avant 1978 -> True / False
#   ES  matrícula histórica (Grupo B, Reglamento de Vehículos Históricos, art. 18) : H + 4 chiffres + 3 lettres -> True ;
#       sinon None (Grupo A : plaque ordinaire conservée + distinctif « H » au pare-brise)
#   US     voir _US_HISTORIQUE (NY, IL…) ; autres États -> None
#   FR, LU, IT, GB et autres États : aucun format propre (plaques noires / d'époque / classe fiscale) -> None
_NL_HISTORISCH = re.compile(r"^(?:[A-Z]{2}\d{4}|\d{4}[A-Z]{2}|\d{2}[A-Z]{2}\d{2})$")
_ES_HISTORICO = re.compile(r"^H\d{4}[BCDFGHJKLMNPRSTVWXYZ]{3}$")
# États-Unis : seulement les États dont le numéro porte une marque officielle.
#   NY  HX / HM en tête ou en fin (DMV NY, Historical plates)
#   IL  suffixe AV (Antique) ou EA (Expanded-Use Antique), « -A » / « -E » à 7 caractères
#       (Illinois State Police, formats de saisie des plaques, 06/2021)
#   WV  Antique Vehicle : AC ou AV + 5 chiffres (DMV WV, fiche Antique Vehicle)
#   NJ  série Historic QQ1000-QQ99999 (MVC NJ, page Historic and Street Rod)
#   NC  Antique Vehicle : 5 chiffres ; Horseless Carriage : 4 chiffres (NCDOT, guide des plaques, 2014)
#   WA  Collector Vehicle 12345CV / CV1234 ; Horseless Carriage 12345HC (Washington State Patrol, 08/2021)
#   CA, TX, PA, FL, OH, GA, MI, VA, TN, IN, MO, MN, CO, SC, AL, LA, OR, OK, CT, UT, IA… : seulement la mention « Historical / Antique » -> None
# Formats « positifs seulement » (_US_HISTORIQUE_INDICE) : un numéro conforme -> True ; sinon None (pas False),
# car le même État délivre aussi des plaques d'époque ou des numéros non distinctifs.
#   MA  préfixe AN (Antique) dans le système de la RMV (RMV, « License Plate Inquiries »)
#   MD  classe L Historic : 00001L, 0L0000, 01Z000, 000Z00, 0Z0000 (MVA, VR-131)
#   WI  Collector : numéro de collectionneur, + lettre pour les véhicules suivants (WisDOT)
#   AZ  Classic Car : série numérique distincte « classic car no. 1 » (A.R.S. 28-2483)
#   KY  Historic Motor Vehicle : numéros consécutifs à partir de 100 (KRS 186.043)
#   HI  Horseless Carriage : série numérique distincte « Horseless Carriage No. 1 » (HRS 249-9)
#   NV  Old Timer / Classic Rod : quatre chiffres (DMV NV, formulaires SP-12 et SP-20)
#   AK  Historic Vehicle : série numérique distincte « Historic Vehicle No. 1 » (AS 28.10.181(b))
#   SC, AL, LA, OR, OK, CT, UT, IA, AR, MS, KS, NM, NE, ID, NH, ME, MT, RI, DE, SD, ND, VT, WY :
#       aucun format de numéro publié -> None
_US_HISTORIQUE_INDICE = {
    "AK": re.compile(r"^\d{1,6}$"),
    "HI": re.compile(r"^\d{1,6}$"),
    "NV": re.compile(r"^\d{4}$"),
    "KY": re.compile(r"^\d{3,6}$"),
    "MA": re.compile(r"^AN[A-Z0-9]{1,6}$"),
    "MD": re.compile(r"^(?:\d{5}L|\dL\d{4}|\d{2}Z\d{3}|\d{3}Z\d{2}|\dZ\d{4})$"),
    "WI": re.compile(r"^\d{1,6}[A-Z]?$"),
    "AZ": re.compile(r"^\d{1,5}$"),
}
_US_HISTORIQUE = {
    "NY": re.compile(r"^(?:HX|HM)|(?:HX|HM)$"),
    "IL": re.compile(r"^(?:[A-Z0-9]{1,6}(?:AV|EA)|[A-Z0-9]{7}[AE])$"),
    "NJ": re.compile(r"^QQ\d{4,5}$"),
    "WV": re.compile(r"^(?:AC|AV)\d{5}$"),
    "NC": re.compile(r"^\d{4,5}$"),
    "WA": re.compile(r"^(?:\d{4,5}CV|CV\d{4,5}|\d{5}HC)$"),
}


def est_plaque_ancetre(pays, numero, etat=""):
    """True / False ; None quand le numéro seul ne permet pas de le savoir (pas de format historique propre)."""
    code = code_pays(pays)
    n = _compact(numero)
    if not n:
        return None
    if code == "US":
        etat = (etat or "").upper()
        motif = _US_HISTORIQUE.get(etat)
        if motif:
            return bool(motif.search(n))
        indice = _US_HISTORIQUE_INDICE.get(etat)
        return True if indice and indice.match(n) else None
    if code == "BE":
        return bool(_BE_PLAQUE_O.match(n))
    if code == "DE":
        return bool(_DE_PLAQUE_H.match(n))
    if code == "NL":
        return bool(_NL_HISTORISCH.match(n))
    if code == "ES":
        return True if _ES_HISTORICO.match(n) else None
    return None



def date_circulation(exemplaire):
    d = getattr(exemplaire, "date_mise_en_circulation", None)
    if d:
        return d
    annee = getattr(exemplaire, "annee_production", None)
    if annee:
        return date(int(annee), int(getattr(exemplaire, "mois_production", None) or 1), 1)
    return None


def age_ans(depuis, jour=None):
    if not depuis:
        return None
    jour = jour or date.today()
    return jour.year - depuis.year - ((jour.month, jour.day) < (depuis.month, depuis.day))


def statut_ancetre(exemplaire, jour=None, categorie_l=False):
    """Statut ancêtre du véhicule pour son pays d'immatriculation, ou None si le pays n'est pas couvert."""
    pays = code_pays(getattr(exemplaire, "pays", "") or "BE")
    if pays == "US":
        regles = REGLES_US.get((getattr(exemplaire, "etat_us", "") or "").upper())
    else:
        regles = REGLES.get(pays)
    if regles is None:
        return None
    jour = jour or date.today()
    depuis = date_circulation(exemplaire)
    age = age_ans(depuis, jour)
    seuil = regles["age_min_categorie_l"] if categorie_l else regles["age_min"]
    plaque_o = est_plaque_ancetre(pays, getattr(exemplaire, "immatriculation", ""), getattr(exemplaire, "etat_us", ""))
    eligible = age is not None and age >= seuil
    annees_restantes = None if age is None or eligible else seuil - age
    regions = []
    for r in regles["regions"]:
        forfait = eligible and (bool(plaque_o) or not r["plaque_o_requise"])
        regions.append({**r, "forfait": forfait})
    return {
        "pays": pays, "depuis": depuis, "age_ans": age, "seuil": seuil, "eligible": eligible,
        "annees_restantes": annees_restantes, "plaque_ancetre": plaque_o, "regles": regles, "regions": regions,
        # La carte n'est affichée que si le véhicule est ancêtre dans son pays (ou État) d'immatriculation :
        # âge (recalculé chaque jour, donc à jour dès la date anniversaire) >= seuil, ou plaque ancêtre reconnue.
        "affiche": eligible or plaque_o is True,
    }
