# -*- coding: utf-8 -*-
"""
Marques allemandes (BMW, Mercedes-Benz, Volkswagen, Audi, Porsche, Opel, Smart…), générations 2000 et après restées
sans couleurs : listes de prix et brochures constructeur (surtout britanniques), en copies publiées par des tiers
(xr793.com…) ou sur les sites presse des constructeurs, signalées en remarque. Code peinture repris seulement s'il est
imprimé dans le document. Finition : celle imprimée (uni / met / pearl…), sinon déduite du nom et signalée.
"""
from . import Cible, Couleur

FIN = {"U": "unie", "M": "metallisee", "N": "nacree", "T": "tricouche", "S": "speciale", "X": "mate", "?": "non_precisee"}

# clé : (marque, [cibles], url, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {}

_NMS, _OMS, _IND = "Pas sur M Sport.", "M Sport seulement.", "BMW Individual."
LISTES.update({
    "bmw_x1_e84_1": ("BMW", [Cible("X1", "E84", "1")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0078768EN_GB/117471",
                     "Liste de prix BMW X1 UK, avril 2010 (site presse BMW Group UK)", 2010, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""),
        ("", "Black Sapphire", "noir", "M", ""), ("", "Cashmere Silver", "beige", "M", ""), ("", "Deep Sea Blue", "bleu_fonce", "M", ""),
        ("", "Graphite Blue", "bleu_fonce", "M", ""), ("", "Marrakesh Brown", "marron", "M", ""), ("", "Space Grey", "gris_anthracite", "M", ""),
        ("", "Sparkling Bronze", "bronze", "M", ""), ("", "Tasman", "vert", "M", "Nom imprimé « Tasman » (Tasman Green)."),
        ("", "Titanium Silver", "argent", "M", ""), ("", "Vermilion Red", "rouge", "M", ""),
    ]),
    "bmw_z4_e89_1": ("BMW", [Cible("Z4", "E89", "1")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0084139EN_GB/128895",
                     "Liste de prix BMW Z4 UK, septembre 2010 (site presse BMW Group UK)", 2010, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Crimson Red", "rouge", "U", "Pas sur M Sport ni sDrive35is."),
        ("", "Jet Black", "noir", "U", "Pas sur M Sport ni sDrive35is."), ("B21", "Atacama Yellow", "jaune", "U", "Seulement avec le pack Pure Impulse (7SM/7SW)."),
        ("", "Black Sapphire", "noir", "M", ""), ("", "Deep Sea Blue", "bleu_fonce", "M", ""),
        ("", "Havanna", "marron", "M", "Pas sur M Sport ni sDrive35is."), ("", "Melbourne Red", "rouge_fonce", "M", _OMS),
        ("", "Orion Silver", "argent", "M", "Pas sur M Sport ni sDrive35is."), ("", "Space Grey", "gris_anthracite", "M", ""),
        ("", "Titanium Silver", "argent", "M", ""),
    ]),
    "bmw_f32_1": ("BMW", [Cible("Série 4", "F32", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-BMW-4-Series-Coupe-Price-List-UK.pdf",
                  "Liste de prix BMW Série 4 Coupé UK, 2014 (copie publiée par xr793.com)", 2013, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", _NMS),
        ("", "Black Sapphire", "noir", "M", ""), ("", "Estoril Blue", "bleu", "M", _OMS), ("", "Glacier Silver", "argent", "M", ""),
        ("", "Imperial Blue", "bleu_fonce", "M", _NMS), ("", "Liquid Blue", "bleu", "M", _NMS), ("", "Melbourne Red", "rouge_fonce", "M", ""),
        ("", "Midnight Blue", "bleu_fonce", "M", _NMS), ("", "Mineral Grey", "gris", "M", ""), ("", "Mineral White", "blanc_nacre", "M", _NMS),
        ("", "Orion Silver", "argent", "M", _NMS), ("", "Sparkling Brown", "marron", "M", _NMS),
        ("", "Citrine Black", "noir", "M", _IND + " Pas en SE ni 435i."), ("", "Moonstone", "argent", "M", _IND + " Pas en SE ni 435i."),
        ("", "Pyrite Brown", "marron", "M", _IND + " Pas en SE ni 435i."), ("", "Tanzanite Blue", "bleu_fonce", "M", _IND + " Pas en SE ni 435i."),
    ]),
})

LISTES.update({
    "bmw_e87_2": ("BMW", [Cible("Série 1", "E87", "2")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0076636EN_GB/111544",
                  "Liste de prix BMW Série 1 3 et 5 portes UK, janvier 2010 (site presse BMW Group UK)", 2010, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Crimson Red", "rouge", "U", _NMS), ("", "Jet Black", "noir", "U", _NMS),
        ("", "Black Sapphire", "noir", "M", ""), ("", "Bluewater", "bleu_clair", "M", ""), ("", "Deep Sea Blue", "bleu_fonce", "M", _NMS),
        ("", "Le Mans Blue", "bleu", "M", _OMS), ("", "Montego Blue", "bleu_fonce", "M", _NMS), ("", "Patagonia Green", "vert_olive", "M", _NMS),
        ("", "Space Grey", "gris_anthracite", "M", ""), ("", "Tahiti Green", "vert", "M", _NMS), ("", "Titanium Silver", "argent", "M", ""),
    ]),
})

LISTES.update({
    "mb_r_w251_2": ("Mercedes-Benz", [Cible("Classe R", "W251", "2")], "https://xr793.com/wp-content/uploads/2022/12/2013-Mercedes-Benz-R-Class-UK.pdf",
                    "Liste de prix Mercedes-Benz Classe R UK, avril 2013 (copie publiée par xr793.com)", 2013, [
        ("040", "Black", "noir", "U", ""), ("650", "Calcite White", "blanc", "U", ""), ("151", "Cinnabar Red", "rouge_fonce", "M", ""),
        ("197", "Obsidian Black", "noir", "M", ""), ("755", "Tenorite Grey", "gris_anthracite", "M", ""), ("775", "Iridium Silver", "argent", "M", ""),
        ("792", "Palladium Silver", "argent", "M", ""), ("794", "Pearl Beige", "beige", "M", ""), ("796", "Citrine Brown", "marron", "M", ""),
        ("799", "Diamond White", "blanc_nacre", "M", "En supplément."), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
    ]),
})

_DSG = "Teintes designo du document non reprises."
LISTES.update({
    "mb_cls_c218_1": ("Mercedes-Benz", [Cible("CLS", "C218", "1")], "https://blog.le-parnass.com/catalogue_pdf/cls_shootingbrake_Pricelist_uk.pdf",
                      "Liste de prix Mercedes-Benz Classe CLS UK, octobre 2012 (copie publiée par blog.le-parnass.com) ; " + _DSG, 2012, [
        ("799", "Diamond White", "blanc_nacre", "M", "En option."), ("197", "Obsidian Black", "noir", "M", ""),
        ("755", "Tenorite Grey", "gris_anthracite", "M", ""), ("775", "Iridium Silver", "argent", "M", ""), ("541", "Thulite Red", "rouge_fonce", "M", ""),
        ("792", "Palladium Silver", "argent", "M", ""), ("963", "Indium Grey", "gris", "M", ""), ("497", "Cuprite Brown", "marron", "M", ""),
        ("794", "Pearl Beige", "beige", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
    ]),
    "mb_sl_r231_1": ("Mercedes-Benz", [Cible("SL", "R231", "1")], "https://cache1.pakwheels.com/system/brochures/617/original/Mercedes-SL-2013-UK.pdf",
                     "Liste de prix Mercedes-Benz Classe SL UK, avril 2013 (copie publiée par pakwheels.com) ; " + _DSG, 2013, [
        ("183", "Magnetite Black", "noir", "M", ""), ("792", "Palladium Silver", "argent", "M", ""),
        ("799", "Diamond White", "blanc_nacre", "M", "En supplément ; seulement avec toit panoramique vario (415 ou 412)."),
        ("526", "Dolomite Brown", "marron", "M", ""), ("775", "Iridium Silver", "argent", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
        ("794", "Pearl Beige", "beige", "M", ""), ("281", "Cerussite Grey", "gris", "X", "Mat ; en supplément ; seulement avec toit panoramique vario (415 ou 412)."),
        ("197", "Obsidian Black", "noir", "M", ""), ("755", "Tenorite Grey", "gris_anthracite", "M", ""),
        ("040", "Black", "noir", "U", ""), ("590", "Fire Opal", "rouge", "U", ""),
    ]),
    "mb_sls_c197": ("Mercedes-AMG", [Cible("SLS", "C197", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-Mercedes-Benz-SLS-AMG-Coupe-Roadster-UK.pdf",
                    "Liste de prix SLS AMG GT Final Edition UK, janvier 2014 (copie publiée par xr793.com) ; " + _DSG, 2014, [
        ("590", "Fire Opal", "rouge", "U", ""), ("197", "Obsidian Black", "noir", "M", ""), ("775", "Iridium Silver", "argent", "M", ""),
        ("756", "AMG Imola Grey", "gris", "M", ""),
    ]),
})

_VWX = "Code imprimé à 2 caractères, écrit doublé comme dans volkswagen.py."
_ORYX = "« Premium Signature » (blanc nacré tricouche) ; en supplément."
def _vw(lignes):
    return [(c * 2, n, t, f, " ".join(x for x in (_VWX, r) if x)) for c, n, t, f, r in lignes]
LISTES.update({
    "vw_eos_1f": ("Volkswagen", [Cible("Eos", "1F", "1")], "https://xr793.com/wp-content/uploads/2022/12/2012-VW-Eos-UK.pdf",
                  "Brochure Volkswagen Eos UK, édition du 1er décembre 2011 (copie publiée par xr793.com)", 2011, _vw([
        ("4Y", "Salsa Red", "rouge", "U", ""), ("A1", "Black", "noir", "U", ""), ("B4", "Candy White", "blanc", "U", ""),
        ("4C", "Rising Blue", "bleu", "M", ""), ("7B", "Silver Leaf", "argent", "M", ""), ("8E", "Reflex Silver", "argent", "M", ""),
        ("P0", "Dark Oak", "marron", "M", ""), ("R0", "Horizon Blue", "bleu_clair", "M", ""), ("X3", "Indium Grey", "gris", "M", ""),
        ("Z2", "Night Blue", "bleu_fonce", "M", ""), ("2T", "Deep Black", "noir", "N", ""),
    ])),
    "vw_up_aa_1": ("Volkswagen", [Cible("up!", "AA", "1")], "https://xr793.com/wp-content/uploads/2022/12/2011-VW-up-UK.pdf",
                   "Brochure Volkswagen up! UK 2011 (copie publiée par xr793.com)", 2011, _vw([
        ("G2", "Tornado Red", "rouge", "U", "Type non imprimé (sans mention métallisée)."), ("B4", "Candy White", "blanc", "U", "Type non imprimé (sans mention métallisée)."),
        ("8E", "Reflex Silver Metallic", "argent", "M", ""), ("Z2", "Night Blue Metallic", "bleu_fonce", "M", ""),
        ("2T", "Deep Black Pearl Effect", "noir", "N", "Teinte de la série up! black."), ("0Q", "Pure White", "blanc", "U", "Teinte de la série up! white."),
    ])),
    "vw_golf_mk7_1": ("Volkswagen", [Cible("Golf", "Mk7", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-VW-Golf-UK.pdf",
                      "Brochure Volkswagen Golf UK 2014 (copie publiée par xr793.com)", 2014, _vw([
        ("0Q", "Pure White", "blanc", "U", "En supplément."), ("0R", "Oryx White", "blanc_nacre", "T", _ORYX), ("5K", "Urano Grey", "gris", "U", ""),
        ("A1", "Black", "noir", "U", ""), ("G2", "Tornado Red", "rouge", "U", ""), ("1K", "Carbon Grey", "gris_anthracite", "M", ""),
        ("6K", "Carmen Red", "rouge_fonce", "M", ""), ("8E", "Reflex Silver", "argent", "M", ""), ("D5", "Pacific Blue", "bleu", "M", ""),
        ("K5", "Tungsten Silver", "argent", "M", ""), ("Z1", "Limestone Grey", "gris", "M", ""), ("Z2", "Night Blue", "bleu_fonce", "M", ""),
        ("P4", "Clearwater Blue", "bleu_clair", "M", ""), ("L9", "Lapiz Blue", "bleu", "M", "Golf R seulement."), ("2T", "Deep Black", "noir", "N", ""),
    ])),
    "vw_golf_mk7_2": ("Volkswagen", [Cible("Golf", "Mk7", "2")], "https://xr793.com/wp-content/uploads/2022/12/2017-VW-Golf-UK.pdf",
                      "Brochure Volkswagen Golf UK 2017 (copie publiée par xr793.com) ; répartition par version illisible", 2017, _vw([
        ("0Q", "Pure White", "blanc", "U", "Sans supplément sur Golf R."), ("5K", "Urano Grey", "gris", "U", ""), ("G2", "Tornado Red", "rouge", "U", ""),
        ("V5", "Black Rubin", "noir", "U", "Sans supplément sur GTD, GTI et GTE."), ("6T", "Turmeric Yellow", "jaune", "M", ""),
        ("8P", "Isaac Blue", "bleu", "M", ""), ("8U", "Peacock Green", "vert", "M", ""), ("H7", "Atlantic Blue", "bleu_fonce", "M", ""),
        ("K5", "Tungsten Silver", "argent", "M", ""), ("K8", "White Silver", "argent", "M", ""), ("X3", "Indium Grey", "gris", "M", ""),
        ("L9", "Lapiz Blue", "bleu", "M", "« Metallic Signature »."), ("2T", "Deep Black", "noir", "N", ""), ("0R", "Oryx White", "blanc_nacre", "T", _ORYX),
    ])),
    "vw_passat_b8_1": ("Volkswagen", [Cible("Passat", "B8", "1")], "https://xr793.com/wp-content/uploads/2022/12/2015-VW-Passat-UK.pdf",
                       "Brochure Volkswagen Passat et Passat Estate UK 2015 (copie publiée par xr793.com)", 2015, _vw([
        ("5K", "Urano Grey", "gris", "U", ""), ("0Q", "Pure White", "blanc", "U", ""), ("K5", "Tungsten Silver", "argent", "M", ""),
        ("8E", "Reflex Silver", "argent", "M", ""), ("I9", "Fortana Red", "rouge_fonce", "M", "Alltrack seulement."), ("4T", "Sand Gold", "beige", "M", ""),
        ("P0", "Dark Oak Brown", "marron", "M", ""), ("4P", "Harvard Blue", "bleu_fonce", "M", ""), ("X3", "Indium Grey", "gris", "M", ""),
        ("Z2", "Night Blue", "bleu_fonce", "M", ""), ("2T", "Deep Black", "noir", "N", ""), ("5P", "Crimson Red", "rouge", "M", "« Metallic Signature »."),
        ("0R", "Oryx White", "blanc_nacre", "T", _ORYX), ("V9", "Habanero Orange", "orange", "?", "« Premium Signature » ; Alltrack seulement."),
    ])),
})

_TTS = "Liste TTS déduite : teintes « S line et Black Edition » (Glacier white, Daytona grey, Misano red) exclues d'après une note de mise en page ambiguë."
LISTES.update({
    "audi_tts_8j": ("Audi S", [Cible("TTS", "8J", "1")], "https://xr793.com/wp-content/uploads/2022/10/2012-Audi-TT-Coupe-Roadster-UK.pdf",
                    "Pricing and Specification Guide Audi TT Coupé et Roadster UK, édition 8.1, août 2012 (copie publiée par xr793.com)", 2012, [
        ("A2", "Brilliant black", "noir", "U", _TTS), ("T9", "Ibis white", "blanc", "U", _TTS), ("Y7", "Dakota grey", "gris_anthracite", "M", _TTS),
        ("S9", "Scuba blue", "bleu", "M", _TTS), ("P5", "Ice silver", "argent", "M", _TTS), ("1G", "Volcano red", "rouge_fonce", "M", _TTS),
        ("4N", "Oolong grey", "gris", "M", _TTS), ("9T", "Sahara silver", "argent", "M", _TTS), ("L8", "Phantom black", "noir", "N", _TTS),
        ("0J", "Samoa orange", "orange", "?", "Teinte propre au TTS ; type non imprimé."), ("H8", "Panther black", "noir", "S", "Teinte propre au TTS ; effet cristal."),
    ]),
})

_P972 = "Brochure Porsche Panamera (970 phase 2), édition 04/13 (copie publiée par stuttcars.com) ; répartition standard / métallisée / spéciale non lisible, finition d'après le nom"
LISTES.update({
    "porsche_970_2": ("Porsche", [Cible("Panamera", "970", "2")], "https://www.stuttcars.com/wp-content/uploads/2021/05/Panamera-970.2-2013-04-EN.pdf", _P972, 2013, [
        ("", "White", "blanc", "?", ""), ("", "Black", "noir", "?", ""), ("", "Carmine Red", "rouge", "?", "Probablement teinte spéciale."),
        ("", "Agate Grey Metallic", "gris", "M", ""), ("", "Basalt Black Metallic", "noir", "M", ""), ("", "Dark Blue Metallic", "bleu_fonce", "M", ""),
        ("", "Rhodium Silver Metallic", "argent", "M", ""), ("", "Carbon Grey Metallic", "gris_anthracite", "M", ""), ("", "Mahogany Metallic", "marron", "M", ""),
        ("", "Yachting Blue Metallic", "bleu_fonce", "M", ""), ("", "Amethyst Metallic", "violet", "M", ""), ("", "GT Silver Metallic", "argent", "M", ""),
        ("", "Ruby Red Metallic", "rouge_fonce", "M", ""), ("", "Cognac Metallic", "marron", "M", ""), ("", "Chestnut Brown Metallic", "marron", "M", ""),
    ]),
})

_VX05 = "Brochure Vauxhall VXR, modèles 2006, édition 1, octobre 2005 (vauxhall.co.uk, archives) ; noms Vauxhall ; type non imprimé sauf Arden Blue ; « Black » et « Sapphire » lus comme Black Sapphire"
_VX13 = "Brochure Vauxhall VXR, modèles 2013, édition 2, mars 2013 (vauxhall.co.uk, archives) ; noms Vauxhall, liste Insignia VXR SuperSport"
def _vx05(cible):
    return [("", "Star Silver", "argent", "?", ""), ("", "Flame Red", "rouge", "?", ""),
            ("", "Arden Blue", "bleu", "N", "Nacré deux couches ; en supplément."), ("", "Black Sapphire", "noir", "?", "")]
LISTES.update({
    "opel_astra_h_opc": ("Opel", [Cible("Astra OPC", "Astra H OPC", "1")], "https://www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/vxr/VXR_October_2005.pdf", _VX05, 2005, _vx05(1)),
    "opel_zafira_b_opc": ("Opel", [Cible("Zafira OPC", "Zafira B OPC", "1")], "https://www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/vxr/VXR_October_2005.pdf", _VX05, 2005, _vx05(1)),
    "opel_vectra_c_opc": ("Opel", [Cible("Vectra OPC", "Vectra C OPC", "1")], "https://www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/vxr/VXR_October_2005.pdf", _VX05, 2005, _vx05(1)),
    "opel_insignia_a_opc": ("Opel", [Cible("Insignia OPC", "Insignia A OPC", "1")], "https://www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/vxr/VXR_March_2013.pdf", _VX13, 2013, [
        ("", "Power Red", "rouge", "U", "Unie deux couches."), ("", "Summit White", "blanc", "U", "« Brilliant » ; en supplément."),
        ("", "Carbon Flash", "noir", "M", "Métallisée deux couches ; en supplément."), ("", "Arden Blue", "bleu", "N", "Nacré deux couches ; en supplément."),
        ("", "Silver Lake", "argent", "M", "Métallisée deux couches ; en supplément."), ("", "Asteroid Grey", "gris", "M", "Métallisée deux couches ; en supplément."),
    ]),
    "smart_fortwo_451": ("Smart", [Cible("Fortwo", "451", "1")], "https://www.evilution.co.uk/wp-content/uploads/smartmanuals/brochures/2010fortwoprice.pdf",
                         "Liste de prix smart fortwo UK, septembre 2010 (copie publiée par evilution.co.uk) ; couleurs des panneaux de carrosserie (option « body panels »), répartition par finition illisible", 2010, [
        ("ECA", "Deep black", "noir", "U", ""), ("EAZ", "Crystal white", "blanc", "U", ""), ("ECF", "Rally red", "rouge", "U", ""),
        ("EAD", "Silver metallic", "argent", "M", ""), ("ECG", "Grey metallic", "gris", "M", ""), ("EAA", "Light blue metallic", "bleu_clair", "M", ""),
        ("ECD", "Matt green", "vert", "X", "Panneaux mats."),
    ]),
})

LISTES.update({
    "smart_fortwo_453_1": ("Smart", [Cible("Fortwo", "453", "1")], "https://www.evilution.co.uk/wp-content/uploads/smartmanuals/brochures/2015pricefortwo.pdf",
                           "Liste de prix smart fortwo UK, juin 2015 (copie publiée par evilution.co.uk) ; couleurs des panneaux de carrosserie, codes d'option imprimés", 2015, [
        ("EAZO", "white", "blanc", "U", ""), ("ECAO", "black", "noir", "U", ""), ("EDAO", "cool silver", "argent", "M", ""),
        ("EBBO", "hazel brown", "marron", "M", ""), ("EDBO", "lava orange", "orange", "M", ""), ("EDDO", "midnight blue", "bleu_fonce", "M", ""),
        ("EDEO", "moon white", "blanc", "X", "Mat."), ("EAIO", "titania grey", "gris", "X", "Mat."),
    ]),
})

_M3E = "Liste de prix BMW M3 Coupé et Cabriolet UK, janvier 2013 (copie publiée sur terryfox.sd43.bc.ca) ; codes de catégorie seulement"
_N500 = "Pas en Limited Edition 500 ni Frozen Silver Edition."
_O500 = "BMW Individual ; Limited Edition 500 seulement."
_M5F = "Liste de prix BMW M5 UK, juillet 2014 (copie publiée par xr793.com) ; codes de catégorie seulement"
LISTES.update({
    "bmw_m3_e92": ("BMW M", [Cible("M3", "E92", "1")], "https://terryfox.sd43.bc.ca/nikitab/files/2022/10/January_pricelist_-_BMW_M3-1.pdf", _M3E, 2013, [
        ("", "Interlagos Blue", "bleu", "M", _N500), ("", "Jerez Black", "noir", "M", _N500), ("", "Le Mans Blue", "bleu", "M", _N500),
        ("", "Melbourne Red", "rouge_fonce", "M", _N500), ("", "Silverstone II", "argent", "M", _N500), ("", "Space Grey", "gris_anthracite", "M", _N500),
        ("", "Mineral White", "blanc_nacre", "M", ""), ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""),
        ("", "Azurite Black", "noir", "M", "BMW Individual. " + _N500), ("", "Moonstone", "argent", "M", "BMW Individual. " + _N500),
        ("", "Ruby Black", "noir", "M", "BMW Individual. " + _N500), ("", "Frozen Silver", "argent", "X", "BMW Individual mat ; Frozen Silver Edition seulement."),
        ("", "Carbon Black", "noir", "M", _O500), ("", "Imola Red", "rouge", "U", _O500), ("", "Santorini Blue", "bleu", "M", _O500),
        ("", "Stratus Grey", "gris", "M", _O500), ("", "Tanzanite Blue", "bleu_fonce", "M", _O500),
    ]),
    "bmw_m5_f10": ("BMW M", [Cible("M5", "F10", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-BMW-M5-Saloon-Price-List-UK.pdf", _M5F, 2014, [
        ("", "Black Sapphire", "noir", "M", ""), ("", "Imperial Blue Xirallic", "bleu_fonce", "M", ""), ("", "Jatoba", "marron", "M", ""),
        ("", "Monte Carlo Blue", "bleu", "M", ""), ("", "Sakhir Orange", "orange", "M", ""), ("", "Silverstone", "argent", "M", ""),
        ("", "Singapore Grey", "gris", "M", ""), ("", "Space Grey", "gris_anthracite", "M", ""), ("", "Alpine White", "blanc", "U", ""),
        ("", "Azurite Black", "noir", "M", "BMW Individual."), ("", "Champagne Quartz", "beige", "M", "BMW Individual."),
        ("", "Citrine Black", "noir", "M", "BMW Individual."), ("", "Moonstone", "argent", "M", "BMW Individual."), ("", "Pyrite Brown", "marron", "M", "BMW Individual."),
        ("", "Frozen Bronze", "bronze", "X", "BMW Individual mat."), ("490", "Frozen Dark Silver", "gris", "X", "BMW Individual mat ; 30 Jahre Edition seulement."),
    ]),
})

LISTES.update({
    "bmw_m3_e92_2010": ("BMW M", [Cible("M3", "E92", "1")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0076678EN_GB/111637",
                        "Liste de prix BMW M3 UK, janvier 2010 (site presse BMW Group UK) ; seules les teintes absentes de la liste 2013 sont reprises", 2010, [
        ("", "Aventurine Silver", "argent", "M", "BMW Individual."), ("", "Monte Carlo Blue", "bleu", "M", "BMW Individual ; M3 Monte Carlo seulement."),
        ("", "Dakar Yellow", "jaune", "?", "BMW Individual ; M3 Dakar seulement ; type non imprimé."),
    ]),
})

LISTES.update({
    "mb_a_w169_2": ("Mercedes-Benz", [Cible("Classe A", "W169", "2")], "https://xr793.com/wp-content/uploads/2022/12/2011-Mercedes-Benz-A-Class-UK.pdf",
                    "Brochure et prix Mercedes-Benz Classe A UK 2011 (copie publiée par xr793.com)", 2011, [
        ("589", "Jupiter Red", "rouge", "U", ""), ("650", "Cirrus White", "blanc", "U", ""), ("696", "Night Black", "noir", "U", ""),
        ("191", "Cosmos Black", "noir", "M", ""), ("240", "Lotus Blue", "bleu", "M", ""), ("391", "Horizon Blue", "bleu_clair", "M", ""),
        ("478", "Delta Green", "vert", "M", ""), ("490", "Steppe Brown", "marron", "M", ""), ("597", "Saturn Red", "rouge_fonce", "M", ""),
        ("761", "Polar Silver", "argent", "M", ""), ("787", "Mountain Grey", "gris", "M", ""),
    ]),
    "amg_gt_c190_1": ("Mercedes-AMG", [Cible("GT", "C190", "1")], "https://mbworld.org/forums/attachments/coupe-roadster/300200d1418410861-ordering-guide-amg-gt-gt-s-mercedes-amg-gt-2-.pdf",
                      "Liste de prix Mercedes-AMG GT UK, octobre 2014 (copie publiée sur mbworld.org) ; " + _DSG, 2014, [
        ("040", "Black", "noir", "U", ""), ("590", "Fire Opal Red", "rouge", "U", ""), ("183", "Magnetite Black", "noir", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("896", "Brilliant Blue", "bleu", "M", ""), ("992", "Selenite Grey", "gris", "M", ""),
        ("278", "AMG Solarbeam", "jaune", "S", "Peinture spéciale AMG, en option."),
    ]),
})

LISTES.update({
    "vw_scirocco_13_1": ("Volkswagen", [Cible("Scirocco", "13", "1")], "https://xr793.com/wp-content/uploads/2022/12/2009-VW-Scirocco-UK.pdf",
                         "Brochure Volkswagen Scirocco UK 2009 (copie publiée par xr793.com)", 2008, _vw([
        ("B4", "Candy White", "blanc", "U", ""), ("4C", "Rising Blue", "bleu", "M", ""), ("4Y", "Salsa Red", "rouge", "U", ""),
        ("8E", "Reflex Silver", "argent", "M", ""), ("P6", "Shadow Blue", "bleu_fonce", "M", ""), ("2T", "Deep Black", "noir", "N", ""),
        ("7C", "Sumatra", "orange", "M", "Teinte classée d'après le nom (Sumatra Orange)."), ("6B", "Viper Green", "vert_clair", "M", "Aussi sur Scirocco R (brochure 2010)."),
        ("9A", "Opal Silver", "argent", "M", ""), ("M8", "Pewter Grey", "gris", "M", ""),
    ])),
    "vw_tiguan_5n_2": ("Volkswagen", [Cible("Tiguan", "5N", "2")], "https://xr793.com/wp-content/uploads/2022/12/2013-VW-Tiguan-UK.pdf",
                       "Brochure Volkswagen Tiguan UK, édition du 1er décembre 2013 (copie publiée par xr793.com)", 2013, _vw([
        ("0Q", "Pure White", "blanc", "U", "Aussi en R-Line."), ("5K", "Urano Grey", "gris", "U", ""), ("0N", "Titanium Beige", "beige", "M", ""),
        ("2K", "Wild Cherry Red", "rouge_fonce", "M", ""), ("4Q", "Java", "marron", "M", ""), ("7B", "Silver Leaf", "argent", "M", ""),
        ("8E", "Reflex Silver", "argent", "M", "Aussi en R-Line."), ("C0", "Blackberry", "violet", "M", ""), ("D5", "Pacific Blue", "bleu", "M", ""),
        ("U5", "Nimbus Grey", "gris", "M", "Aussi en R-Line."), ("Z2", "Night Blue", "bleu_fonce", "M", "Aussi en R-Line."),
        ("2T", "Deep Black", "noir", "N", "Aussi en R-Line."), ("E5", "Venetian Green", "vert", "N", ""),
    ])),
    "vw_beetle_5c": ("Volkswagen", [Cible("Beetle", "5C", "1")], "https://www.thesamba.com/vw/archives/lit/2014_beetle_cabrio_uk/2014%20Beetle%20Beetle%20Cabriolet%20Brochure%20UK.pdf",
                     "Brochure Volkswagen Beetle et Beetle Cabriolet UK, édition du 1er décembre 2013 (copie publiée par thesamba.com) ; liste de la berline", 2013, _vw([
        ("A1", "Black", "noir", "U", "Pas en Turbo Black ni GSR."), ("0Q", "Pure White", "blanc", "U", "Pas en GSR."), ("G2", "Tornado Red", "rouge", "U", "Pas en GSR."),
        ("T1", "Saturn Yellow", "jaune", "U", "De série en GSR ; option en Design, Sport, Turbo Black."), ("0A", "Reef Blue", "bleu", "M", "Sport, Turbo Black, Turbo Silver."),
        ("4Q", "Java", "marron", "M", "Design et Sport."), ("8E", "Reflex Silver", "argent", "M", ""), ("2T", "Deep Black", "noir", "N", ""),
        ("0R", "Oryx White", "blanc_nacre", "T", _ORYX), ("0B", "Moon Rock Silver", "argent", "M", "Design et Sport."),
        ("2R", "Platinum Grey", "gris", "M", ""), ("X0", "Denim Blue", "bleu", "U", "Design, Sport, Turbo Black."),
    ])),
})

_S6C6 = "Teintes du guide A6/S6 sans mention « not available on S6 » ni « S line seulement »."
LISTES.update({
    "audi_rs6_c5": ("Audi RS", [Cible("RS6", "C5", "1")], "https://xr793.com/wp-content/uploads/2022/10/2003-Audi-RS6-Price-List-UK.pdf",
                    "Liste de prix Audi RS 6 quattro UK, janvier 2003 (copie publiée par xr793.com)", 2003, [
        ("", "Avus Silver", "argent", "N", ""), ("", "Daytona Grey", "gris", "N", ""), ("", "Ebony Black", "noir", "N", ""),
        ("", "Goodwood Green", "vert_bouteille", "N", ""), ("", "Misano Red", "rouge", "N", ""), ("", "Mugello Blue", "bleu", "N", ""),
    ]),
    "audi_s6_c6": ("Audi S", [Cible("S6", "C6", "1")], "https://xr793.com/wp-content/uploads/2022/10/2008-Audi-A6-S6-UK.pdf",
                   "Pricing and Specification Guide Audi A6 et S6 UK, août 2008 (copie publiée par xr793.com)", 2008, [
        ("A2", "Brilliant black", "noir", "?", _S6C6), ("3W", "Deep green", "vert_bouteille", "N", _S6C6), ("6A", "Polar blue", "bleu_clair", "M", _S6C6),
        ("L8", "Phantom black", "noir", "N", _S6C6), ("P5", "Ice silver", "argent", "M", _S6C6), ("Q4", "Quartz grey", "gris", "M", _S6C6),
        ("T9", "Ibis white", "blanc", "?", _S6C6), ("5Q", "Condor grey", "gris", "M", _S6C6), ("7X", "Night blue", "bleu_fonce", "N", _S6C6),
        ("7Y", "Aventurine blue", "bleu", "N", _S6C6), ("C8", "Brilliant red", "rouge", "?", _S6C6), ("5N", "Sprint blue", "bleu", "N", _S6C6),
    ]),
})

_ALP = "Teinte exclusive ALPINA, métallisée, en option."
LISTES.update({
    "alpina_d3_f30": ("Alpina", [Cible("D3", "F30", "1")], "https://kurumacatalog.com/wp-content/uploads/2023/05/2017_Alpina_D3_Biturbo_Saloon_Touring_optionlist.pdf",
                      "Liste de prix export ALPINA D3 Biturbo, 09/2017 (copie publiée par kurumacatalog.com) ; autres teintes BMW « metallic paintwork » sans nom", 2017, [
        ("X06", "ALPINA Blue metallic", "bleu", "M", _ALP), ("X09", "ALPINA Green II metallic", "vert_bouteille", "M", _ALP),
        ("300", "Alpine White", "blanc", "U", "En option."), ("668", "Jet Black", "noir", "U", "De série."),
    ]),
    "alpina_b3_f30": ("Alpina", [Cible("B3", "F30", "1")], "https://blog.le-parnass.com/catalogue_pdf/bmw_alpina_b3_biturbo_saloon_turring_pricelist.pdf",
                      "Liste de prix ALPINA B3 Biturbo UK, 04/2013 (copie publiée par blog.le-parnass.com) ; châssis non imprimé, rattaché au F30 d'après la date (F30 dès 03/2013 dans le référentiel)", 2013, [
        ("X06", "ALPINA Blue metallic", "bleu", "M", _ALP), ("X09", "ALPINA Green II metallic", "vert_bouteille", "M", _ALP),
    ]),
})

_MBY = "Brochure Maybach 62 et 62 S, bouclée le 27.04.2010 (copie publiée par auto-brochures.com) ; mêmes codes que la brochure 57 et 62 de 2008 ; type non imprimé ; bicolore possible"
_MBYL = [
    ("260", "Bahamas Blue", "bleu", "?", "Absente de la brochure 2008."), ("947", "Côte d'Azur Dark Blue", "bleu_fonce", "?", ""),
    ("367", "Côte d'Azur Mid Blue", "bleu", "?", ""), ("385", "Côte d'Azur Light Blue", "bleu_clair", "?", ""),
    ("808", "Ireland Dark Green", "vert_bouteille", "?", ""), ("886", "Ireland Mid Green", "vert", "?", ""), ("588", "Ayers Rock Red", "rouge", "?", ""),
    ("491", "Rocky Mountains Dark Brown", "marron", "?", ""), ("697", "Rocky Mountains Light Brown", "beige", "?", ""),
    ("781", "Teide Mid Grey", "gris", "?", ""), ("773", "Teide Light Grey", "gris_clair", "?", ""), ("766", "Nayarite Silver", "argent", "?", ""),
    ("725", "Himalayas Dark Grey", "gris_anthracite", "?", ""), ("756", "Himalayas Mid Grey", "gris", "?", ""), ("770", "Himalayas Light Grey", "gris_clair", "?", ""),
    ("972", "Caspi Black", "noir", "?", ""), ("975", "Lanzarote Chromaflair", "autre", "S", "Peinture à effet ChromaFlair."),
    ("780", "Alaska White", "blanc", "?", ""), ("785", "Antigua White", "blanc", "?", "Absente de la brochure 2008."),
]
LISTES.update({
    "maybach_57": ("Maybach", [Cible("Maybach 57", "W240", "1")], "https://www.auto-brochures.com/makes/maybach/maybach_int-62_62S.pdf", _MBY, 2010, _MBYL),
    "maybach_62": ("Maybach", [Cible("Maybach 62", "V240", "1")], "https://www.auto-brochures.com/makes/maybach/maybach_int-62_62S.pdf", _MBY, 2010, _MBYL + [
        ("161", "Baltic Black", "noir", "?", "Nouvelle teinte annoncée pour la 62 S."), ("721", "Nevada Silver", "argent", "?", "Nouvelle teinte annoncée pour la 62 S."),
    ]),
})

_W205 = "Spécifications Mercedes-Benz Classe C berline et break, Australie, juillet 2017 (copie publiée par australiancar.reviews) ; " + _DSG + " ; colonnes par version lues au mieux"
_U205 = "https://australiancar.reviews/_pdfs/MercedesBenz_CClassSedan-Estate_W205-S205_201707.pdf"
LISTES.update({
    "mb_c_w205_1": ("Mercedes-Benz", [Cible("Classe C", "W205", "1")], _U205, _W205, 2017, [
        ("040", "Black", "noir", "U", ""), ("149", "Polar White", "blanc", "U", ""), ("197", "Obsidian Black", "noir", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""), ("896", "Brilliant Blue", "bleu", "M", ""),
        ("988", "Diamond Silver", "argent", "M", ""), ("992", "Selenite Grey", "gris", "M", ""),
    ]),
    "amg_c63_w205_1": ("Mercedes-AMG", [Cible("C 63", "W205", "1")], _U205, _W205 + " ; teintes de la colonne C 63 S", 2017, [
        ("149", "Polar White", "blanc", "U", ""), ("197", "Obsidian Black", "noir", "M", ""), ("775", "Iridium Silver", "argent", "M", ""),
        ("896", "Brilliant Blue", "bleu", "M", ""), ("992", "Selenite Grey", "gris", "M", ""),
    ]),
})

_AUSMB = "Spécifications Mercedes-Benz Australie (copie publiée par australiancar.reviews) ; répartition par version illisible"
LISTES.update({
    "mb_gla_x156_1": ("Mercedes-Benz", [Cible("GLA", "X156", "1")], "https://australiancar.reviews/_pdfs/MercedesBenz_GLA_X156_Specifications_201512.pdf",
                      "GLA, décembre 2015 ; " + _AUSMB, 2015, [
        ("589", "Jupiter Red", "rouge", "U", ""), ("650", "Cirrus White", "blanc", "U", ""), ("696", "Night Black", "noir", "U", ""),
        ("162", "South Seas Blue", "bleu", "M", ""), ("191", "Cosmos Black", "noir", "M", ""), ("592", "Northern Lights Violet", "violet", "M", ""),
        ("761", "Polar Silver", "argent", "M", ""), ("787", "Mountain Grey", "gris", "M", ""),
        ("175", "Elbaite Green", "vert", "M", "À partir de la production 12/2015."), ("990", "Orient Brown", "marron", "M", ""),
    ]),
    "mb_cla_c117_2": ("Mercedes-Benz", [Cible("CLA", "C117", "2")], "https://australiancar.reviews/_pdfs/MercedesBenz_CLAClass_C117_Specifications_201608.pdf",
                      "CLA Coupé, août 2016 ; " + _AUSMB, 2016, [
        ("589", "Jupiter Red", "rouge", "U", ""), ("650", "Cirrus White", "blanc", "U", ""), ("696", "Night Black", "noir", "U", ""),
        ("191", "Cosmos Black", "noir", "M", ""), ("761", "Polar Silver", "argent", "M", ""), ("787", "Mountain Grey", "gris", "M", ""),
        ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
    ]),
})

_AUSB = "Spécifications BMW Australie (copie publiée par australiancar.reviews)"
_NM50 = "Pas avec le pack M Sport (337) ni en M50d."
_LUX = "Seulement en Luxury Line (7S2)."
LISTES.update({
    "mb_glc_x253_1": ("Mercedes-Benz", [Cible("GLC", "X253", "1")], "https://australiancar.reviews/_pdfs/MercedesBenz_GLC_X253_Specifications_201707.pdf",
                      "GLC, juillet 2017 ; " + _AUSMB + " ; " + _DSG, 2017, [
        ("040", "Black", "noir", "U", ""), ("149", "Polar White", "blanc", "U", ""), ("197", "Obsidian Black", "noir", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""), ("896", "Brilliant Blue", "bleu", "M", ""),
        ("988", "Diamond Silver", "argent", "M", ""), ("992", "Selenite Grey", "gris", "M", ""),
    ]),
    "mb_gle_w166_2": ("Mercedes-Benz", [Cible("GLE", "W166", "2")], "https://australiancar.reviews/_pdfs/MercedesBenz_GLE_W166_Specifications_201706.pdf",
                      "GLE SUV, juin 2017 ; " + _AUSMB + " ; " + _DSG, 2017, [
        ("149", "Polar White", "blanc", "U", ""), ("040", "Black", "noir", "U", ""), ("197", "Obsidian Black", "noir", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("796", "Citrine Brown", "marron", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
        ("896", "Brilliant Blue", "bleu", "M", ""), ("988", "Diamond Silver", "argent", "M", ""), ("992", "Selenite Grey", "gris", "M", ""),
    ]),
    "mb_m_w166_1": ("Mercedes-Benz", [Cible("Classe M", "W166", "1")], "https://australiancar.reviews/_pdfs/MercedesBenz_MClass_W166_Specifications_201407.pdf",
                    "ML-Class, production 07/2014 ; " + _AUSMB + " ; " + _DSG, 2014, [
        ("040", "Black", "noir", "U", "Pas avec la designo edition (DS1)."), ("149", "Polar White", "blanc", "U", "Pas avec la designo edition (DS1)."),
        ("151", "Cinnabar Red", "rouge_fonce", "M", ""), ("197", "Obsidian Black", "noir", "M", "Aussi avec la designo edition (DS1)."),
        ("755", "Tenorite Grey", "gris_anthracite", "M", "Aussi avec la designo edition (DS1)."), ("775", "Iridium Silver", "argent", "M", ""),
        ("792", "Palladium Silver", "argent", "M", ""), ("796", "Citrine Brown", "marron", "M", ""), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
        ("988", "Diamond Silver", "argent", "M", ""),
    ]),
    "bmw_x5_f15": ("BMW", [Cible("X5", "F15", "1")], "https://australiancar.reviews/_pdfs/BMW_X5_F15_Specifications_201707.pdf",
                   "Guide de spécifications BMW X5, Australie, 2017 ; " + _AUSB, 2017, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _NM50), ("475", "Black Sapphire", "noir", "M", ""),
        ("C2P", "Atlas Cedar", "vert_olive", "M", _NM50), ("A52", "Space Grey", "gris_anthracite", "M", ""), ("A83", "Glacier Silver", "argent", "M", ""),
        ("A89", "Imperial Blue Brilliant Effect", "bleu_fonce", "M", _NM50), ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", _NM50),
        ("A96", "Mineral White", "blanc_nacre", "M", ""), ("B53", "Sparkling Brown", "marron", "M", _NM50),
        ("416", "Carbon Black", "noir", "M", "Seulement avec le pack M Sport (337) ou en M50d."),
        ("X03", "Ruby Black", "noir", "M", _IND), ("X13", "Pyrite Brown", "marron", "M", _IND), ("X01", "Pearl Silver", "argent", "M", _IND),
        ("S34", "Azurite Black", "noir", "M", _IND),
    ]),
    "bmw_g30_1": ("BMW", [Cible("Série 5", "G30", "1")], "https://australiancar.reviews/_pdfs/BMW_5Series_G30_Specifications_201703.pdf",
                  "Guide de spécifications BMW Série 5 berline, Australie, mars 2017 ; " + _AUSB, 2017, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _LUX), ("475", "Black Sapphire", "noir", "M", ""),
        ("A83", "Glacier Silver", "argent", "M", _LUX), ("A89", "Imperial Blue Brilliant Effect", "bleu_fonce", "M", _LUX),
        ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", ""), ("A96", "Mineral White", "blanc_nacre", "M", _LUX),
        ("A72", "Cashmere Silver", "beige", "M", _LUX), ("B65", "Jatoba", "marron", "M", _LUX), ("C10", "Mediterranean Blue", "bleu", "M", ""),
        ("C2P", "Atlas Cedar", "vert_olive", "M", _LUX), ("C2Y", "Bluestone", "gris", "M", ""), ("416", "Carbon Black", "noir", "M", "Seulement avec le pack M Sport (337)."),
    ]),
})

_NMSP = "Pas avec le pack M Sport (337)."
LISTES.update({
    "bmw_x6_f16": ("BMW", [Cible("X6", "F16", "1")], "https://australiancar.reviews/_pdfs/BMW_X6_F16_Specifications_201707.pdf",
                   "Guide de spécifications BMW X6, Australie, 2017 ; " + _AUSB, 2017, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _NMSP), ("475", "Black Sapphire", "noir", "M", ""),
        ("C2P", "Atlas Cedar", "vert_olive", "M", _NMSP), ("A52", "Space Grey", "gris_anthracite", "M", ""), ("A83", "Glacier Silver", "argent", "M", _NMSP),
        ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", _NMSP), ("A96", "Mineral White", "blanc_nacre", "M", ""),
        ("C07", "Sparkling Storm Brilliant Effect", "gris_anthracite", "M", _NMSP), ("C06", "Flamenco Red Brilliant Effect", "rouge_fonce", "M", ""),
        ("416", "Carbon Black", "noir", "M", ""), ("S34", "Azurite Black", "noir", "M", _IND), ("X01", "Pearl Silver", "argent", "M", _IND),
        ("X03", "Ruby Black", "noir", "M", _IND), ("X13", "Pyrite Brown", "marron", "M", _IND),
    ]),
    "bmw_x3_g01_1": ("BMW", [Cible("X3", "G01", "1")], "https://australiancar.reviews/_pdfs/BMW_X3_G01_SpecificationGuide_201710.pdf",
                     "Guide de spécifications BMW X3, Australie, octobre 2017 ; " + _AUSB, 2017, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _NMSP), ("416", "Carbon Black", "noir", "M", "Seulement avec le pack M Sport (337)."),
        ("475", "Black Sapphire", "noir", "M", ""), ("A83", "Glacier Silver", "argent", "M", ""), ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", ""),
        ("A96", "Mineral White", "blanc_nacre", "M", _NMSP), ("C07", "Sparkling Storm Brilliant Effect", "gris_anthracite", "M", _NMSP),
        ("C1L", "Terra Brown", "marron", "M", _NMSP), ("C1M", "Phytonic Blue", "bleu", "M", ""),
    ]),
})

_AR = "https://dn760105.eu.archive.org/0/items/audispecificationguidearchives/"
_AUA = "Guide de spécifications Audi Australie (copie publiée sur archive.org) ; pas de code imprimé ; type « solid » déduit de l'absence de mention"
_Q5L = [("", "Brilliant black", "noir", "U", ""), ("", "Ibis white", "blanc", "U", ""),
        ("", "Azores green", "vert", "M", ""), ("", "Floret silver", "argent", "M", ""), ("", "Glacier white", "blanc_nacre", "M", ""),
        ("", "Matador red", "rouge_fonce", "M", ""), ("", "Monsoon grey", "gris", "M", ""), ("", "Manhattan grey", "gris_anthracite", "M", ""),
        ("", "Moonlight blue", "bleu_fonce", "M", ""), ("", "Mythos black", "noir", "M", ""), ("", "Navarra blue", "bleu", "M", "")]
LISTES.update({
    "audi_q5_fy_1": ("Audi", [Cible("Q5", "FY", "1")], _AR + "Audi_Q5_Specification_Guide_August_2019.pdf", "Q5, août 2019 ; " + _AUA, 2019,
        _Q5L + [("", "Turbo blue", "bleu", "U", "Seulement en 50 TDI quattro sport.")]),
    "audi_sq5_fy_1": ("Audi S", [Cible("SQ5", "FY", "1")], _AR + "Audi_SQ5_Specification_Guide_Aug2019.pdf", "SQ5, août 2019 ; " + _AUA, 2019,
        _Q5L + [("", "Turbo blue", "bleu", "U", ""), ("", "Daytona grey", "gris", "N", ""), ("", "Panther black", "noir", "S", "Effet cristal.")]),
    "audi_q8_4m_1": ("Audi", [Cible("Q8", "4M", "1")], _AR + "Audi_Q8_SQ8_specification_guide.pdf",
                     "Q8 et SQ8, mai 2020 ; " + _AUA + " ; teintes métallisées lues dans la seule colonne SQ8 (mise en page)", 2020, [
        ("", "Night Black", "noir", "U", ""), ("", "Carrara white", "blanc", "U", ""), ("", "Glacier white", "blanc_nacre", "M", ""),
        ("", "Floret silver", "argent", "M", ""), ("", "Daytona grey", "gris", "N", ""), ("", "Orca black", "noir", "M", ""),
        ("", "Galaxy blue", "bleu_fonce", "M", ""), ("", "Navarra blue", "bleu", "M", ""), ("", "Dragon orange", "orange", "M", ""),
    ]),
    "audi_rs4_b9": ("Audi RS", [Cible("RS4", "B9", "1")], _AR + "Audi_RS_4_RS_5_Specification_Guide_MY20_130720.pdf", "RS 4 et RS 5, MY20, juillet 2020 ; " + _AUA, 2020, [
        ("", "Nardo Grey", "gris", "U", ""), ("", "Turbo Blue", "bleu", "U", ""), ("", "Glacier white", "blanc_nacre", "M", ""),
        ("", "Mythos black", "noir", "M", ""), ("", "Navarra blue", "bleu", "M", ""), ("", "Sonoma Green", "vert", "M", ""),
        ("", "Tango red", "rouge", "M", ""), ("", "Daytona grey", "gris", "N", ""),
    ]),
})
LISTES["audi_rs5_f5"] = ("Audi RS", [Cible("RS5", "F5", "1")], LISTES["audi_rs4_b9"][2], LISTES["audi_rs4_b9"][3], 2020, LISTES["audi_rs4_b9"][5])
LISTES["audi_tts_8s"] = ("Audi S", [Cible("TTS", "8S", "1")], _AR + "Audi_TT_TTS_Specification_Guide_MY20_Aug19.pdf",
    "TT et TTS, MY20, août 2019 ; " + _AUA + " ; colonnes TT / TTS partiellement illisibles", 2019, [
    ("", "Ibis White", "blanc", "U", ""), ("", "Nano grey", "gris", "M", ""), ("", "Tango red", "rouge", "M", ""), ("", "Mythos black", "noir", "M", ""),
    ("", "Glacier white", "blanc_nacre", "M", ""), ("", "Floret silver", "argent", "M", "Disponibilité TTS incertaine."),
    ("", "Cosmos blue", "bleu", "M", "Disponibilité TTS incertaine."),
])

LISTES.update({
    "audi_q3_f3": ("Audi", [Cible("Q3", "F3", "1")], _AR + "Audi_Q3_Specification_Guide_240420.pdf", "Q3, avril 2020 ; " + _AUA, 2020, [
        ("", "Ibis white", "blanc", "U", ""), ("", "Pulse orange", "orange", "U", ""), ("", "Turbo blue", "bleu", "U", "Seulement sur une des trois versions (illisible)."),
        ("", "Chronos grey", "gris", "M", ""), ("", "Cosmos blue", "bleu", "M", "Pas en 40 TFSI quattro S line."),
        ("", "Floret silver", "argent", "M", "Pas en 40 TFSI quattro S line."), ("", "Glacier white", "blanc_nacre", "M", ""),
        ("", "Mythos black", "noir", "M", ""), ("", "Nano grey", "gris", "M", "Pas en 40 TFSI quattro S line."), ("", "Tango red", "rouge", "M", ""),
        ("", "Daytona grey", "gris", "N", "Seulement sur une des trois versions (illisible)."),
    ]),
    "audi_rsq3_f3": ("Audi RS", [Cible("RS Q3", "F3", "1")], _AR + "Audi_RS_Q3_Specification_Guide_130220.pdf", "RS Q3 et RS Q3 Sportback, février 2020 ; " + _AUA, 2020, [
        ("", "Nardo grey", "gris", "U", ""), ("", "Pulse orange", "orange", "U", ""), ("", "Turbo blue", "bleu", "U", ""), ("", "Kyalami green", "vert", "U", ""),
        ("", "Glacier white", "blanc_nacre", "M", ""), ("", "Tango red", "rouge", "M", ""), ("", "Mythos black", "noir", "M", ""), ("", "Daytona grey", "gris", "N", ""),
    ]),
    "audi_sq7_4m": ("Audi S", [Cible("SQ7", "4M", "1")], _AR + "Audi_Q7_SQ7_Specification_Guide_MY20_020420.pdf", "Q7 et SQ7, MY20, avril 2020 ; colonne SQ7 TDI ; " + _AUA, 2020, [
        ("", "Night black", "noir", "U", ""), ("", "Glacier white", "blanc_nacre", "M", ""), ("", "Florett silver", "argent", "M", ""),
        ("", "Orca black", "noir", "M", ""), ("", "Navarra blue", "bleu", "M", ""), ("", "Matador red", "rouge_fonce", "M", ""), ("", "Daytona grey", "gris", "N", ""),
    ]),
    "audi_a3_8v_2": ("Audi", [Cible("A3", "8V", "2")], _AR + "A3_Sportback_Specification_Guide-nov16.pdf", "A3 Sportback, novembre 2016 ; " + _AUA, 2016, [
        ("", "Brilliant black", "noir", "U", ""), ("", "Ibis white", "blanc", "U", ""), ("", "Vegas yellow", "jaune", "U", ""),
        ("", "Beluga brown", "marron", "M", ""), ("", "Cosmos blue", "bleu", "M", ""), ("", "Florett silver", "argent", "M", ""),
        ("", "Glacier white", "blanc_nacre", "M", ""), ("", "Monsoon grey", "gris", "M", ""), ("", "Mythos black", "noir", "M", ""),
        ("", "Nano grey", "gris", "M", ""), ("", "Tango red", "rouge", "M", ""), ("", "Ara blue", "bleu", "S", "Effet cristal."),
    ]),
    "audi_r8_4s": ("Audi", [Cible("R8", "4S", "1")], _AR + "Audi_R8_spec_sheet_MY20_no_price.pdf", "R8, MY20 (version restylée) ; " + _AUA, 2019, [
        ("", "Ibis white", "blanc", "U", ""), ("", "Vegas yellow", "jaune", "M", ""), ("", "Suzuka grey", "gris", "M", ""), ("", "Florett silver", "argent", "M", ""),
        ("", "Daytona grey", "gris", "N", ""), ("", "Kemora grey", "gris", "M", ""), ("", "Mythos black", "noir", "M", ""), ("", "Tango red", "rouge", "M", ""),
        ("", "Ascari blue", "bleu", "M", "V10 performance quattro seulement."), ("", "Ara blue", "bleu", "S", "Effet cristal ; disponibilité illisible."),
    ]),
})

_G490 = "Code de groupe BMW Individual « 490 » (couleur précise non codée) ; à commander via BMW Group Australia."
_MF8 = [
    ("300", "Alpine White", "blanc", "U", ""), ("475", "Black Sapphire", "noir", "M", ""), ("A29", "Silverstone", "argent", "M", ""),
    ("A96", "Mineral White", "blanc_nacre", "M", ""), ("B39", "Mineral Grey", "gris", "M", ""), ("B67", "Austin Yellow", "jaune", "M", ""),
    ("B68", "Yas Marina Blue", "bleu", "M", ""), ("C1H", "Sakhir Orange II", "orange", "M", ""),
    ("S34", "Azurite Black", "noir", "M", _IND), ("X08", "Champagne Quartz", "beige", "M", _IND), ("X10", "Tanzanite Blue", "bleu_fonce", "M", _IND),
    ("X12", "Smoked Topaz", "marron", "M", _IND), ("", "Frozen Brilliant White", "blanc", "X", _G490), ("", "Frozen Black", "noir", "X", _G490),
    ("", "Frozen Silver II", "argent", "X", _G490), ("", "Frozen Red II", "rouge", "X", _G490),
]
_UMF8 = "https://australiancar.reviews/_pdfs/BMW_M3-M4Coupe-M4Convertible_F80-F82-F83-Specifications_201703.pdf"
_LMF8 = "Guide de spécifications BMW M3 berline, M4 coupé et cabriolet, Australie, mars 2017 ; " + _AUSB + " ; répartition par version illisible"
LISTES.update({
    "mb_e_w213_1": ("Mercedes-Benz", [Cible("Classe E", "W213", "1")], "https://australiancar.reviews/_pdfs/MercedesBenz_EClassSedan_W213_Specifications_201611.pdf",
                    "Classe E berline, octobre 2016 ; " + _AUSMB + " ; " + _DSG, 2016, [
        ("040", "Black", "noir", "U", ""), ("149", "Polar White", "blanc", "U", ""), ("197", "Obsidian Black", "noir", "M", ""),
        ("775", "Iridium Silver", "argent", "M", ""), ("796", "Citrine Brown", "marron", "M", "Pas en E 43."), ("890", "Cavansite Blue", "bleu_fonce", "M", ""),
        ("988", "Diamond Silver", "argent", "M", ""), ("992", "Selenite Grey", "gris", "M", ""), ("997", "Kallaite Green", "vert", "M", ""),
    ]),
    "bmw_m3_f80": ("BMW M", [Cible("M3", "F80", "1")], _UMF8, _LMF8, 2017, _MF8),
    "bmw_m4_f82": ("BMW M", [Cible("M4", "F82", "1")], _UMF8, _LMF8, 2017, _MF8),
    "bmw_g11_2": ("BMW", [Cible("Série 7", "G11", "2")], "https://www.bmw.com.au/content/dam/bmw/marketAU/common/images/BMW_7_Series_Specification_Guide_G11_G12.pdf.asset.1646282330451.pdf",
                  "Guide de spécifications BMW Série 7, Australie, février 2022 (bmw.com.au)", 2022, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _NMSP), ("416", "M Carbon Black", "noir", "M", "Seulement avec le pack M Sport (337) ou en M760Li."),
        ("475", "Black Sapphire", "noir", "M", ""), ("A72", "Cashmere Silver", "beige", "M", "Seulement avec Design Pure Excellence (3E1) ou M760Li V12 Excellence."),
        ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", "Seulement avec Design Pure Excellence (3E1) ou M760Li V12 Excellence."),
        ("A96", "Mineral White", "blanc_nacre", "M", ""), ("C1M", "Phytonic Blue", "bleu", "M", "Seulement avec Design Pure Excellence (3E1) ou M760Li V12 Excellence."),
        ("C28", "M Donington Grey", "gris", "M", "Seulement avec le pack M Sport (337) ou en M760Li."),
        ("C3E", "Bernina Grey Amber effect", "gris", "M", _IND), ("C36", "Dravit Grey", "gris", "M", _IND), ("C3Z", "Tanzanite Blue", "bleu_fonce", "M", _IND),
        ("X1D", "Frozen Bluestone", "gris", "X", _IND + " Mat."),
    ]),
    "bmw_g20_1": ("BMW", [Cible("Série 3", "G20", "1")], "https://xr793.com/wp-content/uploads/2023/10/2022-BMW-3-Series-Sedan-Specs-Guide-AUS.pdf",
                  "Guide de spécifications BMW Série 3 berline, Australie, février 2022 (copie publiée par xr793.com)", 2022, [
        ("300", "Alpine White", "blanc", "U", "Pas avec le Visibility Package (Z1E)."), ("668", "Black", "noir", "U", _LUX + " Pas en M340i xDrive."),
        ("475", "Black Sapphire", "noir", "M", ""), ("A75", "Melbourne Red", "rouge_fonce", "M", _LUX + " Pas en M340i xDrive."),
        ("A96", "Mineral White", "blanc_nacre", "M", ""), ("B39", "Mineral Grey", "gris", "M", ""), ("C1X", "Sunset Orange", "orange", "M", ""),
        ("C1M", "Phytonic Blue", "bleu", "M", _LUX + " Pas en M340i xDrive."), ("C31", "M Portimao Blue", "bleu", "M", "Seulement avec le pack M Sport (337)."),
    ]),
})

_NM50I = "Pas avec le pack M Sport (337) ni en M50i."
LISTES.update({
    "bmw_x7_g07_1": ("BMW", [Cible("X7", "G07", "1")], "https://xr793.com/wp-content/uploads/2023/10/2021-BMW-X7-Spec-Guide-AUS.pdf",
                     "Guide de spécifications BMW X7, Australie, octobre 2021 (copie publiée par xr793.com) ; rattachement de l'intertitre BMW Individual incertain", 2021, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Black", "noir", "U", _NM50I), ("416", "M Carbon Black", "noir", "M", "Seulement avec le pack M Sport (337)."),
        ("475", "Black Sapphire", "noir", "M", ""), ("A90", "Sophisto Grey Brilliant Effect", "gris_anthracite", "M", _NM50I), ("A96", "Mineral White", "blanc_nacre", "M", ""),
        ("C1M", "Phytonic Blue", "bleu", "M", "Seulement avec le pack M Sport (337), Design Pure Excellence (7LY) ou en M50i."),
        ("C27", "Arctic Grey Brilliant Effect", "gris", "M", ""), ("C3D", "Manhattan", "gris", "M", ""), ("C36", "Dravit Grey", "gris", "M", ""),
        ("C3Z", "Tanzanite Blue", "bleu_fonce", "M", ""), ("X1B", "Ametrine", "violet", "M", ""),
    ]),
    "bmw_m2_f87_1": ("BMW M", [Cible("M2", "F87", "1")], "https://australiancar.reviews/_pdfs/BMW_M2_F87_SpecificationGuide_201708.pdf",
                     "Guide de spécifications BMW M2, Australie, août 2017 ; " + _AUSB, 2017, [
        ("300", "Alpine White", "blanc", "U", ""), ("475", "Black Sapphire", "noir", "M", ""), ("B39", "Mineral Grey", "gris", "M", ""),
        ("C16", "Long Beach Blue", "bleu", "M", ""),
    ]),
    "mb_gls_x166_2": ("Mercedes-Benz", [Cible("GLS", "X166", "2"), Cible("GLS 63", "X166", "2")], "https://australiancar.reviews/_pdfs/MercedesBenz_GLS_X166_Specifications_201604.pdf",
                      "GLS, avril 2016 ; " + _AUSMB + " ; " + _DSG + " ; liste commune GLS et Mercedes-AMG GLS 63", 2016, [
        ("040", "Black", "noir", "U", ""), ("149", "Polar White", "blanc", "U", ""), ("197", "Obsidian Black", "noir", "M", "Pas en GLS 350 d de base."),
        ("755", "Tenorite Grey", "gris_anthracite", "M", "Jusqu'à la production 05/2016 ; pas en GLS 350 d de base."), ("775", "Iridium Silver", "argent", "M", "Pas en GLS 350 d de base."),
        ("792", "Palladium Silver", "argent", "M", "Jusqu'à la production 05/2016 ; pas en GLS 350 d de base."), ("796", "Citrine Brown", "marron", "M", "Pas en GLS 350 d de base."),
        ("890", "Cavansite Blue", "bleu_fonce", "M", "Pas en GLS 350 d de base."), ("896", "Brilliant Blue", "bleu", "M", "Dès fin juillet 2016 ; pas en GLS 350 d de base."),
        ("988", "Diamond Silver", "argent", "M", "Pas en GLS 350 d de base."), ("992", "Selenite Grey", "gris", "M", "Dès fin juillet 2016 ; pas en GLS 350 d de base."),
    ]),
})

_VWAU = "Volkswagen Australie ; codes non imprimés ; M = metallic, PM = premium metallic, PE = pearl effect"
LISTES.update({
    "vw_troc_a1_au25": ("Volkswagen", [Cible("T-Roc", "A1", "1")], "https://www.volkswagen.com.au/idhub/content/dam/onehub_pkw/importers/au/pdfs/showroom-brochures-live/VW_PV_T-Roc_MY25_Spec_Jan25.pdf",
                        "Fiche de spécifications T-Roc MY25, avril 2025 ; " + _VWAU + " ; rattachée à la seule génération A1 du référentiel (restylage non distingué)", 2025, [
        ("", "Pure White", "blanc", "U", ""), ("", "Kings Red", "rouge", "M", "Premium metallic."), ("", "Pyrite Silver", "argent", "M", ""),
        ("", "Petroleum Blue", "bleu_fonce", "M", "Style seulement."), ("", "Ravenna Blue", "bleu", "M", "Style seulement."), ("", "Indium Grey", "gris", "M", ""),
        ("", "Lapiz Blue", "bleu", "M", "Premium metallic ; R-Line seulement."), ("", "Deep Black", "noir", "N", "Pearl effect ; R-Line seulement."),
    ]),
    "vw_polo_aw_au27": ("Volkswagen", [Cible("Polo", "AW", "1")], "https://resource.digitaldealer.com.au/pdf/17171729086a4ef98d5d79a373157980.pdf",
                        "Fiche de spécifications Polo MY27 (juin 2026), Life et Style ; " + _VWAU + " ; copie publiée par digitaldealer.com.au", 2026, [
        ("", "Pure White", "blanc", "U", ""), ("", "Vibrant Violet", "violet", "M", ""), ("", "Reflex Silver", "argent", "M", ""),
        ("", "Smokey Grey", "gris", "M", ""), ("", "Reef Blue", "bleu", "M", ""), ("", "Deep Black", "noir", "N", "Pearl effect."),
    ]),
    "vw_touareg_cr_au23": ("Volkswagen", [Cible("Touareg", "CR", "1")], "https://www.volkswagen.com.au/idhub/content/dam/onehub_pkw/importers/au/pdfs/showroom-brochures-live/MY23-Touareg-Full-Brochure.pdf",
                           "Brochure Touareg MY23.5, janvier 2023 ; " + _VWAU + " ; le texte de la brochure cite d'autres teintes, non reprises", 2023, [
        ("", "Pure White", "blanc", "U", ""), ("", "Oyster Silver", "argent", "M", ""), ("", "Silicone Grey", "gris", "M", ""),
        ("", "Meloe Blue", "bleu_fonce", "M", "Premium metallic."), ("", "Malbec Red", "rouge_fonce", "M", "Premium metallic."), ("", "Grenadilla Black", "noir", "M", ""),
    ]),
})

_DD = "copie publiée par digitaldealer.com.au"
LISTES.update({
    "vw_amarok_2h_2_au17": ("Volkswagen", [Cible("Amarok", "2H", "2")], "https://australiancar.reviews/_pdfs/Volkswagen_Amarok-I4_2H-II_Specifications_201702.pdf",
                            "Fiche de spécifications Amarok MY17 (4 cylindres), Volkswagen Australie, février 2017 ; codes imprimés tels quels ; répartition par version non précisée", 2017, [
        ("8E8E", "Reflex Silver", "argent", "M", ""), ("3S3S", "Starlight Blue", "bleu_fonce", "M", ""), ("2T2T", "Deep Black", "noir", "N", "Pearl effect."),
        ("B4B4", "Candy White", "blanc", "U", ""), ("X3X3", "Indium Grey", "gris", "M", ""), ("1B1B", "Mojave Beige", "beige", "M", ""),
    ]),
    "vw_arteon_3h_2_au23": ("Volkswagen", [Cible("Arteon", "3H", "2")], "https://resource.digitaldealer.com.au/pdf/16963677562f47e9fe896b112097156.pdf",
                            "Fiche de spécifications Arteon MY23, juillet 2022 ; " + _VWAU + ", PL = pearlescent ; " + _DD, 2022, [
        ("", "Pyrite Silver", "argent", "M", ""), ("", "Deep Black", "noir", "N", "Pearl effect."), ("", "Manganese Grey", "gris", "M", ""),
        ("", "Kingfisher Blue", "bleu", "M", ""), ("", "Kings Red", "rouge", "M", "Premium metallic."), ("", "Lapiz Blue", "bleu", "M", "Premium metallic."),
        ("", "Oryx White", "blanc_nacre", "T", "Pearlescent (PL), en option payante ; type tricouche déduit du nom."),
    ]),
    "vw_golf_mk8_au22": ("Volkswagen", [Cible("Golf", "Mk8", "1")], "https://resource.digitaldealer.com.au/pdf/2090571806209bf9782463914643609.pdf",
                         "Fiche de spécifications Golf MY22.5, janvier 2022 ; " + _VWAU + ", P = premium ; " + _DD + " ; répartition Golf / Life peu lisible", 2022, [
        ("", "Pure White", "blanc", "U", ""), ("", "Reflex Silver", "argent", "M", "Pas en R-Line ni GTI."), ("", "Deep Black", "noir", "N", "Pearl effect."),
        ("", "Atlantic Blue", "bleu_fonce", "M", ""), ("", "Dolphin Grey", "gris", "M", ""), ("", "Pomelo Yellow", "jaune", "M", "Premium metallic ; pas en GTI."),
        ("", "Moonstone Grey", "gris", "?", "Marqué P (premium) ; R-Line et GTI."), ("", "Kings Red", "rouge", "M", "Premium metallic ; GTI seulement."),
    ]),
    "vw_tiguan_ad1_2_au22": ("Volkswagen", [Cible("Tiguan", "AD1", "2")], "https://resource.digitaldealer.com.au/pdf/1052049611615e3798179d0772465204.pdf",
                             "Fiche de spécifications Tiguan MY22, septembre 2021 ; " + _VWAU + " ; " + _DD, 2021, [
        ("", "Pure White", "blanc", "U", ""), ("", "Reflex Silver", "argent", "M", ""), ("", "Dolphin Grey", "gris", "M", ""),
        ("", "Night Shade Blue", "bleu_fonce", "M", ""), ("", "Kings Red", "rouge", "M", "Pas en R-Line."), ("", "Deep Black", "noir", "N", "Pearl effect."),
    ]),
})

LISTES.update({
    "vw_polo_6c_au15": ("Volkswagen", [Cible("Polo", "6C", "1")], "https://australiancar.reviews/_pdfs/Volkswagen_Polo-GTI_MK5-II_Specifications_201504.pdf",
                        "Fiche de spécifications Polo MY15, mars 2015 ; " + _VWAU + " ; répartition par version lue dans un tableau mal extrait, à vérifier", 2015, [
        ("", "Flash Red", "rouge", "U", ""), ("", "Blue Silk", "bleu", "M", "Pas en GTI."), ("", "Sunset Red", "rouge_fonce", "M", "GTI seulement."),
        ("", "Pepper Grey", "gris_anthracite", "M", "GTI seulement."), ("", "Reflex Silver", "argent", "M", "Pas en GTI."), ("", "Deep Black", "noir", "N", "Pearl effect ; pas en GTI."),
        ("", "Pure White", "blanc", "U", ""), ("", "Cornflower Blue", "bleu", "U", ""),
    ]),
    "vw_touareg_7p_2_au17": ("Volkswagen", [Cible("Touareg", "7P", "2")], "https://australiancar.reviews/_pdfs/Volkswagen_Touareg_7P_Specifications_201609.pdf",
                             "Fiche de spécifications Touareg MY17, septembre 2016 ; " + _VWAU, 2016, [
        ("", "Deep Black", "noir", "N", "Pearl effect."), ("", "Pure White", "blanc", "U", ""), ("", "Canyon Grey", "gris", "M", ""),
        ("", "Tungsten Silver", "argent", "M", ""), ("", "Light Silver", "argent", "M", ""), ("", "Moonlight Blue", "bleu_fonce", "N", "Pearl effect ; pas en V8 TDI R-Line."),
    ]),
})

COULEURS = [
    Couleur(marque, code, nom, teinte, FIN[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}" + ("" if code else " ; code non imprimé") + ".", rem) if x))
    for cle, (marque, cibles, url, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
