# -*- coding: utf-8 -*-
"""
Porsche — couleurs extérieures des catalogues scannés publiés par Porsche Classic (« Colour information », pages
« Classic › Models ») : 911 (997) millésimes 2005 à 2011, Boxster 987 (2005, 2006, 2007, 2009, 2011), Cayman 987
(2005, 2007, 2009, 2011), Cayenne 9PA (2003, 2005, 2008, 2009), 918 Spyder, Carrera GT (Farbkarte 2003), 911 (991) : catalogue 2012 et communiqués
Porsche (Carrera T 2017, nouvelles couleurs de mars 2017 : Crayon pour toutes les 911, Saffron Yellow Metallic pour
les Turbo).
Ces documents ne publient PAS les codes peinture : seules les désignations officielles (anglaises ; allemandes pour la
Carrera GT) et la catégorie (unie, métallisée, spéciale) sont reprises, le code reste à relever sur l'étiquette.
Lecture visuelle des pages. Le document « 997 MY 2012 » reproduit le catalogue de la 991 : non repris.
Années : millésimes des catalogues où la teinte figure (première et dernière occurrence).
"""
from . import Cible, Couleur

URL = "https://files.porsche.com/f/332100/"
S, M, X = "unie", "métallisée", "spéciale"

# catalogue : (cibles, source, {millésime: {catégorie: [désignations]}})
_997_06 = {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
           M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Midnight Blue Metallic", "Carmon Red Metallic",
               "Atlas Grey Metallic", "Meteor Grey Metallic", "Cobalt Blue Metallic", "Forest Green Metallic"],
           X: ["Slate Grey Metallic", "GT Silver Metallic", "Lapis Blue Metallic", "Lagoon Green Metallic",
               "Dark Olive Metallic"]}
_997_09 = {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
           M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Dark Blue Metallic", "Ruby Red Metallic",
               "Macadamia Metallic", "Meteor Grey Metallic", "Aqua Blue Metallic", "Porsche Racing Green Metallic"],
           X: ["Cream White", "GT Silver Metallic", "Atlas Grey Metallic", "Malachite Green Metallic",
               "Nordic Gold Metallic"]}
_987_05 = {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
           M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Midnight Blue Metallic", "Carmon Red Metallic",
               "Atlas Grey Metallic", "Seal Grey Metallic", "Lapis Blue Metallic", "Forest Green Metallic"],
           X: ["Slate Grey Metallic", "GT Silver Metallic", "Cobalt Blue Metallic", "Lagoon Green Metallic",
               "Dark Olive Metallic"]}
_987_06 = {S: _987_05[S], M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Midnight Blue Metallic",
                              "Carmon Red Metallic", "Atlas Grey Metallic", "Seal Grey Metallic", "Lapis Blue Metallic",
                              "Forest Green Metallic"],
           X: ["Slate Grey Metallic", "GT Silver Metallic", "Cobalt Blue Metallic", "Lagoon Green Metallic",
               "Dark Olive Metallic"]}
_987_11 = {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
           M: ["Basalt Black Metallic", "Platinum Silver Metallic", "Dark Blue Metallic", "Macadamia Metallic",
               "Meteor Grey Metallic", "Aqua Blue Metallic"],
           X: ["Cream White", "GT Silver Metallic", "Amethyst Metallic", "Ruby Red Metallic",
               "Porsche Racing Green Metallic"]}
_cay_03 = {S: ["Black", "Marine Blue", "Ivory White"],
           M: ["Basalt Black Metallic", "Lapis Blue Metallic", "Lagoon Green Metallic", "Carmon Red Metallic",
               "Crystal Silver Metallic", "Titanium Metallic", "Jarama Beige Metallic", "Prosecco Metallic"]}

CATALOGUES = [
    ([Cible("911", "997")], "997 (catalogues 2005 à 2011)", {
        2005: (URL + "40a19ad692/997-2005-colour-information-int.pdf",
               {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
                M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Midnight Blue Metallic", "Carmon Red Metallic",
                    "Atlas Grey Metallic", "Seal Grey Metallic", "Lapis Blue Metallic", "Lagoon Green Metallic"],
                X: ["Slate Grey Metallic", "GT Silver Metallic", "Cobalt Blue", "Pine Green Metallic",
                    "Dark Olive Metallic"]}),
        2006: (URL + "ade08e8085/997-2006-colour-information-int.pdf", _997_06),
        2007: (URL + "11f7af88e8/997-2007-colour-information-int.pdf", _997_06),
        2008: (URL + "30940af51a/997-2008-colour-information-int.pdf",
               {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
                M: ["Basalt Black Metallic", "Arctic Silver Metallic", "Midnight Blue Metallic", "Ruby Red Metallic",
                    "Macadamia Metallic", "Meteor Grey Metallic", "Cobalt Blue Metallic", "Forest Green Metallic"],
                X: ["Slate Grey Metallic", "GT Silver Metallic", "Atlas Grey Metallic", "Malachite Green Metallic",
                    "Dark Olive Metallic"]}),
        2009: (URL + "7a8ce87eba/997-2009-colour-information-int.pdf", _997_09),
        2010: (URL + "f6bc9dfe26/997-2010-colour-information-int.pdf", _997_09),
        2011: (URL + "0a4080a281/997-2011-colour-information-int.pdf",
               {S: ["Black", "Guards Red", "Carrara White", "Speed Yellow"],
                M: ["Basalt Black Metallic", "Platinum Silver Metallic", "Dark Blue Metallic", "Macadamia Metallic",
                    "Ice Blue Metallic", "Meteor Grey Metallic", "Aqua Blue Metallic", "Porsche Racing Green Metallic",
                    "Arctic Silver Metallic"],
                X: ["Cream White", "GT Silver Metallic", "Ruby Red Metallic", "Amethyst Metallic",
                    "Atlas Grey Metallic"]}),
    }),
    ([Cible("911", "991", phase="1")], "911 (991) phase 1, catalogue 2012 (classé « 997 MY 2012 » par Porsche Classic)", {
        2012: (URL + "58f86d552c/997-2012-colour-information-int.pdf",
               {S: ["White", "Racing Yellow", "Guards Red", "Black"],
                M: ["Platinum Silver Metallic", "Aqua Blue Metallic", "Dark Blue Metallic", "Mahogany Metallic",
                    "Anthracite Brown Metallic", "Agate Grey Metallic", "Basalt Black Metallic"],
                X: ["GT Silver Metallic", "Lime Gold Metallic", "Cognac Metallic"]}),
    }),
    ([Cible("911", "991", phase="2", variantes=r"Carrera T")], "911 Carrera T (991), communiqué de lancement du 23.10.2017", {
        2018: ("https://download.newsroom.porsche.com/dam/jcr:b4a23e4f-118a-477f-b171-cb9b93174b41/"
               "PI20171023e%20-%20Less%20is%20more%20%20the%20new%20Porsche%20911%20Carrera%20T.pdf",
               {S: ["Black", "Lava Orange", "Guards Red", "Racing Yellow", "White", "Miami Blue"],
                M: ["Carrara White Metallic", "Jet Black Metallic", "GT Silver Metallic"]}),
    }),
    ([Cible("911", "991", phase="2")], "911 (991) phase 2, communiqué « nouvelle année-modèle » de mars 2017", {
        None: ("https://newsroom.porsche.com/en/products/porsche-new-model-year-connectivity-colours-innovations-13535.html",
               {X: ["Crayon"]}),
    }),
    ([Cible("911", "991", phase="2", variantes=r"Turbo")], "911 Turbo / Turbo S (991), communiqué de mars 2017", {
        None: ("https://newsroom.porsche.com/en/products/porsche-new-model-year-connectivity-colours-innovations-13535.html",
               {X: ["Saffron Yellow Metallic"]}),
    }),
    ([Cible("718 Cayman", "982c", variantes=r"GT4(?! RS)"), Cible("718 Boxster", "982", variantes=r"Spyder(?! RS)")],
     "718 Cayman GT4 / 718 Spyder (4.0, 420 ch), communiqué Porsche du 08.09.2020", {
        2021: ("https://download.newsroom.porsche.com/dam/jcr:ecd0dca7-3912-440f-ab1b-2596002c6b28/"
               "PI20200908e_Porsche%20dual-clutch%20transmission%20now%20also%20for%20flagship%20718%20models.pdf",
               {X: ["Python Green"]}),
    }),
    ([Cible("Boxster", "987")], "Boxster 987 (catalogues 2005 à 2011)", {
        2005: (URL + "4b0b05391d/boxster-2005-colour-information-int.pdf", _987_05),
        2006: (URL + "ac206db29a/boxster-2006-colour-information-int.pdf", _987_06),
        2007: (URL + "724f589324/boxster-2007-colour-information-int.pdf", _997_06),
        2009: (URL + "d6430fb2b9/boxster-2009-colour-information-int.pdf", _997_09),
        2011: (URL + "8198ad7fa0/boxster-2011-colour-information-int.pdf", _987_11),
    }),
    ([Cible("Cayman", "987c")], "Cayman 987 (catalogues 2005 à 2011)", {
        2005: (URL + "042c60dc8f/cayman-2005-colour-information-int.pdf", _987_05),
        2007: (URL + "e091208819/cayman-2007-colour-information-int.pdf", _997_06),
        2009: (URL + "a778871442/cayman-2009-colour-information-int.pdf", _997_09),
        2011: (URL + "a9f2402318/cayman-2011-colour-information-int.pdf",
               {S: _987_11[S], M: _987_11[M] + ["Peridot Metallic"], X: _987_11[X]}),
    }),
    ([Cible("Cayenne", "9PA")], "Cayenne 9PA (catalogues 2003 à 2009)", {
        2003: (URL + "0d812fb8ff/cayenne-e1-2003-colour-information-int.pdf", _cay_03),
        2005: (URL + "7442fe2c8e/cayenne-e1-2005-colour-information-int.pdf", _cay_03),
        2008: (URL + "d97b1f95a3/cayenne-e1-2008-colour-information-int.pdf",
               {S: ["Black", "Sand White"],
                M: ["Basalt Black Metallic", "Marine Blue Metallic", "Dark Olive Metallic", "Carmon Red Metallic",
                    "Crystal Silver Metallic", "Meteor Grey Metallic", "Jarama Beige Metallic", "Olive Green Metallic"]}),
        2009: (URL + "43092a0cdd/cayenne-e1-2009-colour-information-int.pdf",
               {S: ["Black", "Sand White"],
                M: ["Basalt Black Metallic", "Marine Blue Metallic", "Macadamia Metallic", "Crystal Silver Metallic",
                    "Meteor Grey Metallic", "Jarama Beige Metallic", "Olive Green Metallic"]}),
    }),
    ([Cible("Cayenne", "9PA", variantes=r"GTS")], "Cayenne 9PA GTS, teintes spéciales réservées au GTS", {
        2008: (URL + "d97b1f95a3/cayenne-e1-2008-colour-information-int.pdf", {X: ["GTS Red", "Nordic Gold Metallic"]}),
        2009: (URL + "43092a0cdd/cayenne-e1-2009-colour-information-int.pdf", {X: ["GTS Red", "Nordic Gold Metallic"]}),
    }),
    ([Cible("918 Spyder", "918")], "918 Spyder (catalogue de personnalisation)", {
        None: (URL + "0b22086228/918-spyder-color-information-en.pdf",
               {S: ["White", "Black", "Racing Yellow", "Guards Red"],
                M: ["Rhodium Silver Metallic", "Basalt Black Metallic", "Sapphire Blue Metallic", "Dark Blue Metallic",
                    "Meteor Grey Metallic", "GT Silver Metallic"],
                X: ["Liquid Metal Silver", "Liquid Metal Chrome Blue"]}),
    }),
    ([Cible("Carrera GT", "980")], "Carrera GT (Farbkarte 2003)", {
        None: (URL + "097ea8f4ce/carrera-gt-2003-farbinformation-de.pdf",
               {S: ["Schwarz", "Indischrot", "Fayencegelb"],
                M: ["GT-Silbermetallic", "Basaltschwarzmetallic", "Sealgraumetallic"]}),
    }),
]

TEINTES_EN = [
    ("python green", "vert_clair"), ("platinum silver", "argent"), ("aqua blue", "bleu"), ("mahogany", "marron"), ("anthracite brown", "marron"),
    ("agate grey", "gris"), ("lime gold", "or"), ("cognac", "bronze"), ("lava orange", "orange"),
    ("miami blue", "bleu_clair"), ("crayon", "gris_clair"), ("jet black", "noir"), ("saffron yellow", "jaune"),
    ("liquid metal chrome blue", "bleu_clair"), ("liquid metal silver", "argent"), ("nordic gold", "bronze"),
    ("macadamia", "marron"), ("prosecco", "beige"), ("jarama beige", "beige"), ("cream white", "creme"),
    ("ivory", "creme"), ("sand white", "creme"), ("carrara white", "blanc"), ("white", "blanc"), ("weiß", "blanc"),
    ("basalt", "noir"), ("schwarz", "noir"), ("black", "noir"),
    ("guards red", "rouge"), ("indischrot", "rouge"), ("gts red", "rouge"), ("carmon red", "rouge_fonce"),
    ("ruby red", "rouge_fonce"), ("amethyst", "violet"),
    ("speed yellow", "jaune"), ("racing yellow", "jaune"), ("fayencegelb", "jaune"),
    ("seal grey", "gris_anthracite"), ("sealgrau", "gris_anthracite"), ("slate grey", "gris"), ("atlas grey", "gris"),
    ("meteor grey", "gris"), ("titanium", "gris"),
    ("silver", "argent"), ("silber", "argent"),
    ("midnight blue", "bleu_fonce"), ("dark blue", "bleu_fonce"), ("marine blue", "bleu_fonce"),
    ("lapis blue", "bleu_fonce"), ("ice blue", "bleu_clair"), ("aqua blue", "bleu"), ("cobalt blue", "bleu"),
    ("sapphire blue", "bleu"),
    ("dark olive", "vert_olive"), ("olive green", "vert_olive"), ("peridot", "vert_clair"),
    ("forest green", "vert_bouteille"), ("racing green", "vert_bouteille"), ("pine green", "vert_bouteille"),
    ("lagoon green", "vert_bouteille"), ("malachite green", "vert"),
]


def _teinte(nom):
    n = nom.lower()
    return next((t for mot, t in TEINTES_EN if mot in n), "autre")


def _finition(nom, categorie):
    n = nom.lower()
    if "liquid metal" in n:
        return "speciale"
    if "saffron yellow" in n:
        return "quadricouche"            # peinture quatre couches avec ponçage intermédiaire (communiqué 2017)
    return "metallisee" if "metallic" in n else "unie"


def _construire():
    res = []
    for cibles, libelle, millesimes in CATALOGUES:
        vus = {}
        for annee, (source, groupes) in millesimes.items():
            for categorie, noms in groupes.items():
                for nom in noms:
                    d = vus.setdefault(nom, {"annees": set(), "categories": [], "source": source})
                    if annee:
                        d["annees"].add(annee)
                    if categorie not in d["categories"]:
                        d["categories"].append(categorie)
                    d["source"] = source            # dernier catalogue où la teinte figure
        for nom, d in vus.items():
            a = sorted(d["annees"])
            res.append(Couleur(
                marque="Porsche", code="", nom=nom, teinte=_teinte(nom), finition=_finition(nom, d["categories"]),
                cibles=cibles, source=d["source"], annees=(a[0], a[-1]) if a else (None, None),
                remarques=(f"Porsche Classic, {libelle} ; teinte {', '.join(d['categories'])}"
                           + (f" ; millésimes {', '.join(str(x) for x in a)}" if a else "")
                           + ". Code peinture non publié dans ce document : à relever sur l'étiquette du véhicule."),
            ))
    return res


COULEURS = _construire()
