# -*- coding: utf-8 -*-
"""
Marques américaines, générations 2000 et après — couleurs extérieures relevées dans des documents constructeur
(brochures, « spec sheets », « fact sheets », listes de prix), en copies publiées par des tiers (xr793.com surtout),
signalées en remarque. Pas de code peinture sauf mention : le code reste à relever sur l'étiquette du véhicule.
Finition d'après le nom imprimé : Tintcoat / Tri-Coat → tricouche ; Pearl / Pearlcoat → nacrée ; Metallic → métallisée ;
sinon non précisée. Teinte : classement CarsCosts d'après le nom.
"""
from . import Cible, Couleur


def finition(nom):
    n = nom.lower()
    if "chromaflair" in n:
        return "speciale"
    if "tintcoat" in n or "tri-coat" in n or "tricoat" in n:
        return "tricouche"
    if "pearl" in n:
        return "nacree"
    if "metallic" in n:
        return "metallisee"
    return "non_precisee"


# clé : (marque, [cibles], url, libellé, millésime/année, [(nom, teinte, remarque)])
LISTES = {}
LISTES.update({
    "cobalt_08": ("Chevrolet", [Cible("Cobalt", "Delta", "1")], "https://xr793.com/wp-content/uploads/2024/03/2008-Chevrolet-Cobalt-Spec-Sheet.pdf",
                  "Chevrolet Cobalt 2008, « select specifications »", 2007, [
        ("Victory Red", "rouge", ""), ("Black", "noir", ""), ("Imperial Blue Metallic", "bleu_fonce", ""), ("Slate Metallic", "gris", ""),
        ("Rally Yellow", "jaune", ""), ("Blue Flash Metallic", "bleu", ""), ("Ultra Silver Metallic", "argent", ""),
        ("Sandstone Metallic", "beige", ""), ("Summit White", "blanc", ""),
        ("Sport Red Tintcoat", "rouge_fonce", "Teinte en supplément (rattachement de la mention incertain)."),
    ]),
    "hhr_07": ("Chevrolet", [Cible("HHR", "Delta", "1")], "https://xr793.com/wp-content/uploads/2024/03/2007-Chevrolet-HHR-Spec-Sheet.pdf",
               "Chevrolet HHR 2007, « select specifications »", 2006, [
        ("Imperial Blue Metallic", "bleu_fonce", ""), ("Sport Red Metallic", "rouge_fonce", ""), ("Golden Teal Metallic", "turquoise", ""),
        ("Majestic Amethyst Metallic", "violet", ""), ("Sunburst Orange II Metallic", "orange", ""), ("Black", "noir", ""),
        ("Sandstone Metallic", "beige", ""), ("Dark Silver Metallic", "gris", ""), ("Silverstone Metallic", "argent", ""),
        ("Summit White", "blanc", "Avec le pack Bright Chrome Exterior Appearance seulement ; pas en LS."),
    ]),
    "aveo_07": ("Chevrolet", [Cible("Aveo", "T250", "1")], "https://xr793.com/wp-content/uploads/2025/02/2007-Chevrolet-Aveo-Fact-Sheet.pdf",
                "Chevrolet Aveo 4 portes 2007, fiche « select specifications »", 2006, [
        ("Victory Red", "rouge", ""), ("Black", "noir", ""), ("Bright Blue", "bleu", ""), ("Sport Red", "rouge_fonce", ""),
        ("Spicy Orange", "orange", ""), ("Summer Yellow", "jaune", ""), ("Icelandic Blue", "bleu_clair", ""),
        ("Medium Gray", "gris", ""), ("Cosmic Silver", "argent", ""), ("Summit White", "blanc", ""),
    ]),
    "avalanche_05": ("Chevrolet", [Cible("Avalanche", "GMT800 / GMT900", "1")], "https://xr793.com/wp-content/uploads/2023/07/2005-Chevrolet-Avalanche-Spec-Sheet.pdf",
                     "Chevrolet Avalanche 2005, « select specifications » (génération GMT800)", 2004, [
        ("Dark Blue Metallic", "bleu_fonce", ""), ("Bermuda Blue Metallic", "bleu", ""),
        ("Sunburst Orange II Metallic", "orange", "À partir de janvier 2005."), ("Sport Red Metallic", "rouge_fonce", ""),
        ("Sandstone Metallic", "beige", "Jusqu'en décembre 2004."), ("Victory Red", "rouge", ""), ("Dark Gray Metallic", "gris_anthracite", ""),
        ("Summit White", "blanc", ""), ("Silver Birch Metallic", "argent", ""), ("Black", "noir", ""),
    ]),
    "cruze_11": ("Chevrolet", [Cible("Cruze", "J300", "1")], "https://xr793.com/wp-content/uploads/2017/07/2011-Chevrolet-Cruze.pdf",
                 "Brochure Chevrolet Cruze 2011 (États-Unis)", 2010, [
        ("Ice Blue Metallic", "bleu_clair", ""), ("Crystal Red Metallic Tintcoat", "rouge_fonce", "Teinte en supplément ; pas en LS."),
        ("Silver Ice Metallic", "argent", ""), ("Summit White", "blanc", ""), ("Imperial Blue Metallic", "bleu_fonce", ""),
        ("Taupe Gray Metallic", "gris", ""), ("Black Granite Metallic", "noir", "Teinte en supplément."), ("Gold Mist Metallic", "beige", "Pas en LS."),
    ]),
    "corvette_06": ("Chevrolet Corvette", [Cible("Corvette", "C6", "1")], "https://xr793.com/wp-content/uploads/2023/07/2006-Chevrolet-Corvette-Spec-Sheet.pdf",
                    "Chevrolet Corvette 2006, « select specifications » ; renvois de notes rattachés au mieux (texte désordonné)", 2005, [
        ("Victory Red", "rouge", ""), ("Le Mans Blue Metallic", "bleu", "Teinte en supplément."), ("Velocity Yellow", "jaune", "Teinte en supplément."),
        ("Monterey Red Metallic", "rouge_fonce", "Teinte en supplément ; pas en Z06."), ("Daytona Sunset Orange Metallic", "orange", ""),
        ("Black", "noir", ""), ("Arctic White", "blanc", "Pas en Z06."), ("Machine Silver Metallic", "argent", ""),
    ]),
})

LISTES.update({
    "sonic_12": ("Chevrolet", [Cible("Sonic", "Gamma II", "1")], "https://xr793.com/wp-content/uploads/2017/07/2012-Chevrolet-Sonic.pdf",
                 "Brochure Chevrolet Sonic 2012 (États-Unis)", 2011, [
        ("Inferno Orange Metallic", "orange", "Teinte en supplément."), ("Victory Red", "rouge", ""), ("Summit White", "blanc", ""),
        ("Black", "noir", ""), ("Silver Ice Metallic", "argent", ""), ("Cyber Gray Metallic", "gris_anthracite", "Disponible en cours de millésime."),
        ("Crystal Red Tintcoat", "rouge_fonce", "Teinte en supplément."), ("Blue Topaz Metallic", "bleu", "Disponible en cours de millésime."),
    ]),
    "spark_13": ("Chevrolet", [Cible("Spark", "M300", "1")], "https://xr793.com/wp-content/uploads/2017/07/2013-Chevrolet-Spark.pdf",
                 "Brochure Chevrolet Spark 2013 (États-Unis)", 2012, [
        ("Salsa", "rouge", ""), ("Black Granite", "noir", "Teinte en supplément."), ("Silver Ice", "argent", ""),
        ("Techno Pink", "rose", ""), ("Lemonade", "jaune", ""), ("Denim", "bleu", ""), ("Summit White", "blanc", ""), ("Jalapeño", "vert_clair", ""),
    ]),
    "camaro_11": ("Chevrolet", [Cible("Camaro", "5e gén.", "1")], "https://xr793.com/wp-content/uploads/2020/02/2011-Chevrolet-Camaro-V3.pdf",
                  "Brochure Chevrolet Camaro 2011 (États-Unis) ; trois noms reconstitués (texte altéré)", 2010, [
        ("Summit White", "blanc", ""), ("Inferno Orange Metallic", "orange", ""), ("Cyber Gray Metallic", "gris_anthracite", ""),
        ("Victory Red", "rouge", ""), ("Imperial Blue Metallic", "bleu_fonce", "Teinte en supplément."), ("Rally Yellow", "jaune", "Teinte en supplément."),
        ("Red Jewel Tintcoat", "rouge_fonce", "Teinte en supplément ; pas en LS."), ("Synergy Green", "vert_clair", "Disponibilité limitée ; teinte en supplément."),
        ("Silver Ice Metallic", "argent", ""), ("Black", "noir", ""),
    ]),
    "volt_13": ("Chevrolet", [Cible("Volt", "Voltec", "1")], "https://courses.edx.org/assets/courseware/v1/f12115a36daeb6984db2893acdf6082f/asset-v1:DelftX+eCARS1x+3T2019+type@asset+block/Chevrolet_US_Volt_2013.pdf",
                "Brochure Chevrolet Volt 2013 (États-Unis)", 2012, [
        ("Black", "noir", ""), ("Blue Topaz Metallic", "bleu", "Pas avec l'intérieur Jet Black/Spice Red."),
        ("Viridian Joule", "vert", "Teinte en supplément ; pas avec l'intérieur Jet Black/Spice Red."),
        ("Crystal Red Tintcoat", "rouge_fonce", "Teinte en supplément ; pas avec l'intérieur Jet Black/Spice Red."),
        ("Cyber Gray Metallic", "gris_anthracite", ""), ("Silver Ice Metallic", "argent", ""), ("White Diamond Tricoat", "blanc_nacre", "Teinte en supplément."),
        ("Summit White", "blanc", ""), ("Silver Topaz Metallic", "gris", "Pas avec l'intérieur Jet Black/Spice Red."),
    ]),
})

_TT = "Existe aussi en bicolore avec Arizona Beige Metallic ou Silver Metallic selon la finition."
LISTES.update({
    "f150_06": ("Ford", [Cible("F-150", "P221", "1")], "https://xr793.com/wp-content/uploads/2016/10/2006-Ford-F150.pdf",
                "Brochure Ford F-150 2006 (États-Unis) ; tableau par finition lu au mieux", 2005, [
        ("Oxford White", "blanc", _TT), ("Arizona Beige Metallic", "beige", ""), ("Bright Red", "rouge", _TT),
        ("Dark Toreador Red Metallic", "rouge_fonce", _TT), ("Aspen Green Metallic", "vert_bouteille", _TT),
        ("Medium Wedgewood Blue Metallic", "bleu", _TT), ("True Blue Metallic", "bleu_fonce", _TT), ("Silver Metallic", "argent", ""),
        ("Dark Shadow Grey Metallic", "gris_anthracite", _TT), ("Dark Stone Metallic", "gris", _TT), ("Black", "noir", _TT),
        ("Smokestone Metallic", "gris", "Lariat ; nouvelle teinte 2006."),
        ("Dark Copper Metallic", "bronze", "King Ranch seulement, en bicolore avec Arizona Beige Metallic."),
    ]),
    "explorer_08": ("Ford", [Cible("Explorer", "U152", "1")], "https://xr793.com/wp-content/uploads/2016/10/2008-Ford-Explorer.pdf",
                    "Brochure Ford Explorer 2008 (États-Unis)", 2007, [
        ("White Suede", "blanc", "Nouvelle teinte 2008 ; XLT, Eddie Bauer, Ironman."), ("Redfire Metallic", "rouge_fonce", "XLT, Eddie Bauer, Ironman."),
        ("Dark Blue Pearl Metallic", "bleu_fonce", "XLT, Eddie Bauer."), ("Silver Birch Metallic", "argent", "XLT, Limited, Ironman."),
        ("Stone Green Metallic", "vert_olive", "Nouvelle teinte 2008."), ("Black", "noir", ""),
        ("Vapor Silver Metallic", "argent", "Nouvelle teinte 2008 ; XLT, Limited."), ("Dark Cherry Metallic", "rouge_fonce", "Eddie Bauer, Limited."),
        ("White Sand Tri-Coat Metallic", "blanc_nacre", "Limited seulement ; en supplément."),
    ]),
    "mustang_08": ("Ford", [Cible("Mustang", "S197", "1")], "https://www.mustangspecs.com/wp-content/uploads/2020/05/2008-Ford-Mustang-Sales-Brochures.pdf",
                   "Brochure Ford Mustang 2008 (États-Unis)", 2007, [
        ("Performance White", "blanc", ""), ("Grabber Orange", "orange", ""), ("Torch Red", "rouge", ""),
        ("Dark Candy Apple Red Metallic", "rouge_fonce", ""), ("Alloy Metallic", "gris", ""), ("Windveil Blue Metallic", "bleu_clair", ""),
        ("Vista Blue Metallic", "bleu", ""), ("Silver Metallic", "argent", ""), ("Vapor Silver Metallic", "argent", ""), ("Black", "noir", ""),
    ]),
    "edge_08": ("Ford", [Cible("Edge", "CD3", "1")], "https://xr793.com/wp-content/uploads/2016/10/2008-Ford-Edge.pdf",
                "Brochure Ford Edge 2008 (États-Unis) ; tableau par finition lu au mieux", 2007, [
        ("Black", "noir", ""), ("Blazing Copper Metallic", "bronze", ""), ("Crème Brûlée", "beige", ""),
        ("Dark Ink Blue Metallic", "bleu_fonce", "Nouvelle teinte 2008."), ("Light Ice Blue Metallic", "bleu_clair", "Nouvelle teinte 2008."),
        ("Redfire Metallic", "rouge_fonce", ""), ("Vapor Silver Metallic", "argent", "Nouvelle teinte 2008."),
        ("White Sand Tri-Coat Metallic", "blanc_nacre", "SEL et Limited seulement ; nouvelle teinte 2008."),
    ]),
    "fusion_09": ("Ford", [Cible("Fusion", "CD3", "1")], "https://xr793.com/wp-content/uploads/2022/07/2009-Ford-Fusion-CN.pdf",
                  "Brochure Ford Fusion 2009 (Ford du Canada, orthographe canadienne)", 2008, [
        ("Smokestone Metallic", "gris", "Nouvelle teinte 2009."), ("Brilliant Silver Metallic", "argent", "Nouvelle teinte 2009."),
        ("Redfire Metallic", "rouge_fonce", ""), ("Dark Ink Blue Metallic", "bleu_fonce", ""), ("Sport Blue Metallic", "bleu", "Nouvelle teinte 2009."),
        ("Moss Green Metallic", "vert_olive", ""), ("White Suede", "blanc", ""),
        ("White Platinum Tri-Coat Metallic", "blanc_nacre", "Nouvelle teinte 2009."), ("Vapour Silver Metallic", "argent", ""),
        ("Tuxedo Black Metallic", "noir", "Nouvelle teinte 2009."),
    ]),
    "escape_09": ("Ford", [Cible("Escape", "ZC / ZD", "1")], "https://xr793.com/wp-content/uploads/2022/07/2009-Ford-Escape-CN.pdf",
                  "Brochure Ford Escape et Escape Hybrid 2009 (Ford du Canada)", 2008, [
        ("Torch Red Metallic", "rouge", "XLT seulement ; nouvelle teinte 2009."), ("Redfire Metallic", "rouge_fonce", "Pas en Hybrid."),
        ("Sport Blue Metallic", "bleu", "XLT seulement ; nouvelle teinte 2009."), ("Light Sage Metallic", "vert_clair", "Pas en Hybrid."),
        ("Brilliant Silver Metallic", "argent", "Nouvelle teinte 2009."), ("Sterling Grey Metallic", "gris", "Pas en Hybrid ; nouvelle teinte 2009."),
        ("Black Pearl Slate Metallic", "gris_anthracite", ""), ("Black", "noir", ""), ("White Suede", "blanc", "Nouvelle teinte 2009."),
        ("Light Ice Blue Metallic", "bleu_clair", "Hybrid seulement."), ("Kiwi Green Metallic", "vert_clair", "Hybrid seulement."),
    ]),
})

LISTES.update({
    "caliber_08": ("Dodge", [Cible("Caliber", "PM", "1")], "https://xr793.com/wp-content/uploads/2016/11/2008-Dodge-Caliber.pdf",
                   "Brochure Dodge Caliber 2008 (États-Unis)", 2007, [
        ("Bright Silver Metallic", "argent", ""), ("Brilliant Black Crystal Pearl", "noir", "Nom imprimé « Brilliant Black Crystal »."),
        ("Inferno Red Crystal Pearl", "rouge_fonce", ""), ("Light Khaki Metallic", "beige", "Pas en SRT4 (lecture du tableau incertaine)."),
        ("Steel Blue Metallic", "bleu", "Pas en SRT4 (lecture du tableau incertaine)."), ("Stone White", "blanc", "Pas en SRT4."),
        ("Sunburst Orange Pearl", "orange", ""), ("Surf Blue Pearl", "bleu", "Pas en SRT4."),
    ]),
    "charger_07": ("Dodge", [Cible("Charger", "LX", "1")], "https://xr793.com/wp-content/uploads/2016/11/2007-Dodge-charger-Fleet.pdf",
                   "Guide « Fleet » Chrysler 2007, chapitre Dodge Charger", 2006, [
        ("Bright Silver Metallic", "argent", ""), ("Brilliant Black Crystal Pearl", "noir", ""), ("Inferno Red Crystal Pearl", "rouge_fonce", ""),
        ("Marine Blue Pearl", "bleu_fonce", "Nouvelle teinte 2007."), ("Silver Steel Metallic", "gris", ""),
        ("Steel Blue Metallic", "bleu", "Nouvelle teinte 2007."), ("Stone White", "blanc", ""), ("TorRed", "rouge", "Nouvelle teinte 2007 ; pas en SE."),
    ]),
    "challenger_14": ("Dodge", [Cible("Challenger", "LC", "1")], "https://www.dodge.com/assets/pdf/brochure/challenger.pdf",
                      "Brochure Dodge Challenger 2014 (dodge.com)", 2013, [
        ("Bright White", "blanc", ""), ("Billet Silver Metallic", "argent", ""), ("TorRed", "rouge", ""),
        ("Granite Crystal Metallic", "gris_anthracite", ""), ("Redline Red Tri-Coat Pearl", "rouge", ""),
        ("Phantom Black Tri-Coat Pearl", "noir", ""), ("Jazz Blue Pearl", "bleu", ""), ("Pitch Black", "noir", ""),
        ("Ivory Tri-Coat Pearl", "creme", ""), ("Header Orange", "orange", ""), ("Plum Crazy", "violet", "Disponibilité limitée."),
    ]),
    "journey_12": ("Dodge", [Cible("Journey", "JC", "1")], "https://xr793.com/wp-content/uploads/2016/11/2012-Dodge-Journey.pdf",
                   "Brochure Dodge Journey 2012 (États-Unis)", 2011, [
        ("Bright Silver Metallic", "argent", ""), ("Brilliant Black Crystal Pearl", "noir", ""), ("Copperhead Pearl", "bronze", ""),
        ("Brilliant Red Tri-Coat Pearl", "rouge", ""), ("Storm Gray Pearl", "gris", ""), ("Blue Pearl", "bleu", ""),
        ("Pearl White Tri-Coat", "blanc_nacre", ""), ("White", "blanc", ""),
    ]),
})

LISTES.update({
    "compass_08": ("Jeep", [Cible("Compass", "MK", "1")], "https://xr793.com/wp-content/uploads/2016/11/2008-Jeep-Compass.pdf",
                   "Brochure Jeep Compass 2008 (États-Unis) ; renvois de notes rattachés au mieux", 2007, [
        ("Brilliant Black Crystal Pearl", "noir", ""), ("Light Khaki Metallic", "beige", "Pas avec le Rallye Group."),
        ("Surf Blue Pearl", "bleu", "Pas avec le Rallye Group."), ("Bright Silver Metallic", "argent", ""), ("Steel Blue Metallic", "bleu", ""),
        ("Inferno Red Crystal Pearl", "rouge_fonce", "Teinte en supplément."), ("Jeep Green Metallic", "vert_bouteille", "Teinte en supplément."),
        ("Stone White", "blanc", "Pas avec le Rallye Group."), ("Sunburst Orange Pearl", "orange", "Teinte en supplément ; pas avec le Rallye Group."),
    ]),
    "patriot_11": ("Jeep", [Cible("Patriot", "MK74", "1")], "https://xr793.com/wp-content/uploads/2016/11/2011-Jeep-Patriot.pdf",
                   "Brochure Jeep Patriot 2011 (États-Unis)", 2010, [
        ("Brilliant Black Crystal Pearl", "noir", ""), ("Bright Silver Metallic", "argent", ""), ("Deep Cherry Red Crystal Pearl", "rouge_fonce", ""),
        ("Dark Charcoal Pearl", "gris_anthracite", "Disponibilité limitée."), ("Bright White", "blanc", ""), ("Blackberry Pearl", "violet", ""),
        ("Mineral Gray Metallic", "gris", "Disponible en cours de millésime."), ("Natural Green Pearl", "vert_olive", "Disponibilité limitée."),
    ]),
    "liberty_11": ("Jeep", [Cible("Cherokee", "KK", "1")], "https://xr793.com/wp-content/uploads/2016/11/2011-Jeep-Liberty.pdf",
                   "Brochure Jeep Liberty 2011 (États-Unis ; Liberty = Cherokee KK)", 2010, [
        ("Natural Green Pearl", "vert_olive", ""), ("Dark Charcoal Pearl", "gris_anthracite", ""), ("Deep Cherry Red Crystal Pearl", "rouge_fonce", ""),
        ("Bright White", "blanc", ""), ("Blackberry Pearl", "violet", ""), ("Light Sandstone Metallic", "beige", ""),
        ("Brilliant Black Crystal Pearl", "noir", ""), ("Bright Silver Metallic", "argent", ""),
    ]),
    "grand_cherokee_08": ("Jeep", [Cible("Grand Cherokee", "WK", "1")], "https://xr793.com/wp-content/uploads/2016/11/2008-Jeep-Grand-Cherokee.pdf",
                          "Brochure Jeep Grand Cherokee 2008 (États-Unis)", 2007, [
        ("Jeep Green Metallic", "vert_bouteille", "Pas en SRT8 ; teinte en supplément."), ("Steel Blue Metallic", "bleu", ""),
        ("Red Rock Crystal Pearl", "rouge_fonce", "Teinte en supplément."), ("Black", "noir", ""),
        ("Light Graystone Pearl", "gris_clair", "Pas en SRT8."), ("Mineral Gray Metallic", "gris", "Pas en SRT8 ni Overland ; teinte en supplément."),
        ("Bright Silver Metallic", "argent", ""), ("Stone White", "blanc", "Pas en SRT8 ni Overland."),
    ]),
})

_PT2 = "Bicolores imprimés « Black over » Bright Silver Metallic, Blue Pearl Coat, Red Crystal Pearl Coat et Linen Gold Metallic (non repris séparément)."
LISTES.update({
    "pt_cruiser_05": ("Chrysler", [Cible("PT Cruiser", "PT", "1")], "https://xr793.com/wp-content/uploads/2016/11/2005-Chrysler-PT-Cruiser.pdf",
                      "Brochure Chrysler PT Cruiser 2005 (États-Unis) ; répartition berline / cabriolet non lisible", 2004, [
        ("Bright Silver Metallic", "argent", ""), ("Black", "noir", _PT2), ("Midnight Blue Pearl Coat", "bleu_fonce", ""),
        ("Inferno Red Crystal Pearl Coat", "rouge_fonce", ""), ("Electric Blue Pearl Coat", "bleu", ""), ("Dark Plum Pearl Coat", "violet", ""),
        ("Cool Vanilla", "creme", ""), ("Linen Gold Metallic", "or", ""),
    ]),
    "crossfire_05": ("Chrysler", [Cible("Crossfire", "ZH", "1")], "https://xr793.com/wp-content/uploads/2016/11/2005-Chrysler-Crossfire.pdf",
                     "Brochure Chrysler Crossfire 2005 (États-Unis) ; répartition par version d'après les renvois", 2004, [
        ("Alabaster White", "blanc", "Coupé et Roadster Limited."), ("Classic Yellow", "jaune", "Roadster Limited."),
        ("Blaze Red Crystal Pearl Coat", "rouge", "Coupé et Roadster Limited."), ("Sapphire Silver", "argent", "Aucun renvoi imprimé."),
        ("Blue Metallic", "bleu", "Limited et SRT-6."), ("Graphite Metallic", "gris_anthracite", "Limited et SRT-6."),
        ("Aero Blue", "bleu_clair", "Limited et SRT-6."), ("Black Clearcoat", "noir", "Toutes versions."),
    ]),
    "sebring_06": ("Chrysler", [Cible("Sebring", "JR", "1")], "https://xr793.com/wp-content/uploads/2016/11/2006-Chrysler-Sebring-Sedan.pdf",
                   "Brochure Chrysler Sebring Sedan 2006 (États-Unis) ; noms abrégés tels qu'imprimés", 2005, [
        ("Bright Silver Metallic", "argent", "Aussi en TSi."), ("Brilliant Black", "noir", "Aussi en TSi (« Brilliant Black Crystal Pearl »)."),
        ("Silver Steel Metallic", "gris", "Aussi en TSi."), ("Inferno Red", "rouge_fonce", ""), ("Light Almond", "beige", ""),
        ("Magnesium", "gris", ""), ("Satin Jade", "vert", ""), ("Stone White", "blanc", ""), ("Midnight Blue", "bleu_fonce", ""),
    ]),
})

_PREM = "Teinte « Premium » en supplément (rattachement d'après la mise en page)."
LISTES.update({
    "cts_07": ("Cadillac", [Cible("CTS", "Sigma", "1")], "https://xr793.com/wp-content/uploads/2021/11/2007-Cadillac-CTS-Spec-Sheet.pdf",
               "Cadillac CTS 2007, « select specifications » ; type de peinture non imprimé", 2006, [
        ("Infrared", "rouge", _PREM), ("Black Raven", "noir", ""), ("Blue Chip", "bleu", ""), ("Thunder Gray", "gris", _PREM),
        ("Sunset Blue", "bleu_fonce", ""), ("Radiant Bronze", "bronze", ""), ("Gold Mist", "beige", ""),
        ("White Diamond", "blanc_nacre", _PREM), ("Light Platinum", "argent", ""),
    ]),
    "cts_08": ("Cadillac", [Cible("CTS", "Sigma II", "1")], "https://xr793.com/wp-content/uploads/2021/11/2008-Cadillac-CTS-Spec-Sheet.pdf",
               "Cadillac CTS 2008 (nouvelle génération), « select specifications »", 2007, [
        ("Crystal Red Tintcoat", "rouge_fonce", _PREM), ("Black Raven", "noir", ""), ("Blue Chip", "bleu", ""),
        ("Thunder Gray ChromaFlair", "gris", _PREM + " Peinture à effet ChromaFlair."), ("Sunset Blue", "bleu_fonce", ""),
        ("Radiant Bronze", "bronze", ""), ("Gold Mist", "beige", ""), ("White Diamond Tricoat", "blanc_nacre", _PREM),
        ("Light Platinum", "argent", ""), ("Black Cherry", "rouge_fonce", ""),
    ]),
    "escalade_08": ("Cadillac", [Cible("Escalade", "GMT900", "1")], "https://xr793.com/wp-content/uploads/2021/11/2008-Cadillac-Escalade-ESV-Spec-Sheet.pdf",
                    "Cadillac Escalade ESV 2008, « select specifications » ; noms sur deux colonnes séparés d'après la mise en page", 2007, [
        ("Infrared Tintcoat", "rouge", _PREM), ("Black Raven", "noir", ""), ("Blue Chip", "bleu", ""), ("Stealth Gray", "gris_anthracite", ""),
        ("Gold Mist", "beige", ""), ("Quicksilver", "argent", ""), ("White Diamond Tricoat", "blanc_nacre", _PREM),
    ]),
})

LISTES.update({
    "rendezvous_06": ("Buick", [Cible("Rendezvous", "U-body", "1")], "https://xr793.com/wp-content/uploads/2020/04/2006-Buick-Rendezvous-Spec-Sheet.pdf",
                      "Buick Rendezvous 2006, « select specifications »", 2005, [
        ("Cardinal Red Metallic", "rouge_fonce", ""), ("Black Onyx", "noir", ""),
        ("Dark Platinum Metallic", "gris", "Seulement en teinte basse avec Platinum Metallic, CXL et CXL Plus ; en supplément."),
        ("Cashmere Metallic", "beige", ""),
        ("Sandstone Metallic", "beige", "Seulement en teinte basse avec Cappuccino Frost Metallic, CXL et CXL Plus ; en supplément."),
        ("Sagemist Metallic", "vert_clair", ""), ("Blue Frost Metallic", "bleu_clair", ""), ("Cappuccino Frost Metallic", "marron", ""),
        ("Platinum Metallic", "argent", ""), ("Frost White", "blanc", ""),
    ]),
    "lacrosse_05": ("Buick", [Cible("LaCrosse", "W-body", "1")], "https://xr793.com/wp-content/uploads/2023/07/2005-Buick-LaCrosse-Spec-Sheet.pdf",
                    "Buick LaCrosse 2005, « select specifications » ; noms sur deux colonnes séparés d'après la mise en page", 2004, [
        ("White Opal", "blanc", ""), ("Sterling Silver Metallic", "argent", ""), ("Glacier Blue Metallic", "bleu_clair", ""),
        ("Steelmist Metallic", "gris", ""), ("Cashmere Metallic", "beige", ""), ("Deep Sapphire Metallic", "bleu_fonce", ""),
        ("Cardinal Red Metallic", "rouge_fonce", ""), ("Black Onyx", "noir", ""),
    ]),
    "lacrosse_11": ("Buick", [Cible("LaCrosse", "Epsilon II", "1")], "https://www.slideshare.net/slideshow/2011-buicklacrossetoledospecsheet/5893977",
                    "Buick LaCrosse 2011, « spec sheet » de concessionnaire (copie publiée sur slideshare.net)", 2010, [
        ("Quicksilver Metallic", "argent", ""), ("White Diamond Tricoat", "blanc_nacre", "Teinte en supplément."),
        ("Gold Mist Metallic", "beige", ""), ("Summit White", "blanc", ""), ("Carbon Black Metallic", "noir", "Teinte en supplément."),
        ("Midnight Blue Metallic", "bleu_fonce", ""), ("Red Jewel Tintcoat", "rouge_fonce", "Teinte en supplément."),
        ("Mocha Steel Metallic", "marron", ""),
    ]),
})

_XC = "Teinte en supplément."
LISTES.update({
    "terrain_24": ("GMC", [Cible("Terrain", "D2XX", "1")], "https://xr793.com/wp-content/uploads/2024/03/2024-GMC-Terrain.pdf",
                   "Brochure GMC Terrain 2024 (dernier millésime de la génération D2XX)", 2023, [
        ("Deep Bronze Metallic", "bronze", _XC + " Denali seulement ; disponibilité limitée."),
        ("Riptide Metallic", "turquoise", _XC + " Pas en Denali ; disponibilité limitée."), ("Summit White", "blanc", ""),
        ("White Frost Tricoat", "blanc_nacre", _XC + " Pas en SLE ni Elevation Edition."), ("Volcanic Red Tintcoat", "rouge", _XC),
        ("Ebony Twilight Metallic", "noir", _XC), ("Sterling Metallic", "argent", _XC), ("Downpour Metallic", "bleu", _XC + " Pas en AT4."),
    ]),
})

LISTES.update({
    "vibe_06": ("Pontiac", [Cible("Vibe", "E130", "1")], "https://xr793.com/wp-content/uploads/2017/02/2006-Pontiac-Vibe-Web.pdf",
                "Pontiac Vibe 2006, « select specifications » ; noms commerciaux courts tels qu'imprimés, découpage de la grille incertain", 2005, [
        ("Salsa", "rouge", ""), ("Abyss", "noir", ""), ("Neptune", "bleu_fonce", ""), ("Lava", "orange", "Teinte classée d'après le nom seulement."),
        ("Stealth", "gris_anthracite", "Teinte classée d'après le nom seulement."), ("Moonstone", "gris", ""), ("Platinum", "argent", ""), ("Frosty", "blanc", ""),
    ]),
    "aura_08": ("Saturn", [Cible("Aura", "Aura", "1")], "https://xr793.com/wp-content/uploads/2021/12/2008-Saturn-Aura-Spec-Sheet.pdf",
                "Saturn Aura 2008, « select specifications »", 2007, [
        ("Golden Cashmere", "beige", ""), ("Cream White", "creme", ""), ("Deep Blue", "bleu_fonce", ""),
        ("Jewel Red Tintcoat", "rouge_fonce", "Teinte en supplément (rattachement probable)."), ("Bronzed Pewter", "bronze", ""),
        ("Techno Gray", "gris", ""), ("Silver Pearl", "argent", "Teinte en supplément (rattachement probable)."),
        ("Carbon Flash", "noir", ""), ("Ocean Mist", "bleu_clair", ""),
    ]),
    "vue_09": ("Saturn", [Cible("Vue", "Vue", "2")], "https://xr793.com/wp-content/uploads/2017/02/2009-Saturn-Vue.pdf",
               "Brochure Saturn Vue 2009 (États-Unis)", 2008, [
        ("Polar White", "blanc", ""), ("Black Onyx", "noir", ""), ("Deep Blue", "bleu_fonce", ""), ("Gold Mist", "beige", ""),
        ("Ruby Red", "rouge_fonce", "Jusqu'à l'hiver 2008."), ("Quicksilver Gray", "argent", ""), ("Techno Gray", "gris", ""),
        ("Chili Pepper Red", "rouge", "En supplément, à partir de l'hiver 2008 ; pas en Hybrid."),
        ("Mystic Blue", "bleu", "En supplément ; pas en Hybrid."), ("Aquamarine", "turquoise", "Pas en Hybrid."),
        ("Crystal Red Tintcoat", "rouge_fonce", "En supplément, à partir de l'hiver 2008."),
    ]),
})

_MKZ = "Le document précise : toutes les teintes sont métallisées sauf White Suede et Black."
LISTES.update({
    "mkz_08": ("Lincoln", [Cible("Zephyr (nouvelle génération)", "CD338", "1")], "https://xr793.com/wp-content/uploads/2016/10/2008-Lincoln-MKZ.pdf",
               "Brochure Lincoln MKZ 2008 (États-Unis ; MKZ = Zephyr renommée)", 2007, [
        ("Silver Birch", "argent", _MKZ, "metallisee"), ("Dark Ink Blue", "bleu_fonce", "Nouvelle teinte 2008. " + _MKZ, "metallisee"),
        ("Light Sage", "vert_clair", _MKZ, "metallisee"), ("Dune Pearl", "beige", _MKZ, "nacree"),
        ("White Suede", "blanc", "Nouvelle teinte 2008 ; non métallisée.", "unie"), ("Moss Green", "vert_olive", "Nouvelle teinte 2008. " + _MKZ, "metallisee"),
        ("Black", "noir", "Non métallisée.", "unie"), ("Vapor Silver", "argent", "Nouvelle teinte 2008. " + _MKZ, "metallisee"),
        ("Vivid Red", "rouge", _MKZ, "metallisee"),
    ]),
    "navigator_10": ("Lincoln", [Cible("Navigator", "U326", "1")], "https://xr793.com/wp-content/uploads/2016/10/2010-Lincoln-Navigator.pdf",
                     "Brochure Lincoln Navigator et Navigator L 2010 (États-Unis)", 2009, [
        ("White Platinum Metallic Tri-Coat", "blanc_nacre", "Teinte en supplément."), ("Sterling Grey Metallic", "gris", ""),
        ("Ingot Silver Metallic", "argent", ""), ("Dark Blue Pearl Metallic", "bleu_fonce", ""), ("Royal Red Metallic", "rouge_fonce", ""),
        ("Tuxedo Black Metallic", "noir", ""),
    ]),
    "h3_09": ("Hummer", [Cible("H3", "H3", "1")], "https://xr793.com/wp-content/uploads/2018/10/2009-Hummer-H3.pdf",
              "Brochure Hummer H3 2009 (États-Unis)", 2008, [
        ("Black", "noir", ""), ("Birch White", "blanc", ""), ("Victory Red", "rouge", ""), ("Boulder Gray Metallic", "gris", ""),
        ("All Terrain Blue", "bleu", ""), ("Graphite Metallic", "gris_anthracite", ""), ("Solar Flare Metallic", "orange", "Teinte en supplément."),
        ("Carbon Black Metallic", "noir", "Teinte en supplément."), ("Sonoma Red Metallic", "rouge_fonce", "H3X seulement."),
    ]),
    "h2_05": ("Hummer", [Cible("H2", "H2", "1")], "https://xr793.com/wp-content/uploads/2023/07/2005-Hummer-H2-SUT-Spec-Sheet.pdf",
              "Hummer H2 SUT 2005, « spec sheet » ; découpage des noms d'après la mise en page", 2004, [
        ("Black", "noir", ""), ("Stealth Gray Metallic", "gris_anthracite", ""), ("Pewter Metallic", "gris", ""),
        ("Desert Sand Metallic", "beige", ""), ("Red Metallic", "rouge", ""), ("Yellow", "jaune", ""), ("White", "blanc", ""),
    ]),
})

LISTES.update({
    "ram_ds_13": ("Ram", [Cible("1500", "DS", "1")], "https://www.ramtrucks.com/assets/pdf/brochures/2013_ram_1500.pdf",
                  "Brochure Ram 1500 2013 (ramtrucks.com)", 2012, [
        ("Black", "noir", ""), ("Black Gold Pearl", "noir", ""), ("Bright Silver Metallic", "argent", ""), ("Bright White", "blanc", ""),
        ("Copperhead Pearl", "bronze", ""), ("Deep Cherry Red Crystal Pearl", "rouge_fonce", ""), ("Flame Red", "rouge", ""),
        ("Maximum Steel Metallic", "bleu_fonce", ""), ("Mineral Gray Metallic", "gris", ""), ("Prairie Pearl", "beige", ""),
        ("True Blue Pearl", "bleu", ""), ("Western Brown Pearl", "marron", ""),
    ]),
})

COULEURS = [
    Couleur(marque, "", ligne[0], ligne[1], ligne[3] if len(ligne) > 3 else finition(ligne[0]), cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (copie publiée par {url.split('/')[2]}) ; pas de code imprimé.", ligne[2]) if x))
    for cle, (marque, cibles, url, libelle, annee, lignes) in LISTES.items() for ligne in lignes
]
