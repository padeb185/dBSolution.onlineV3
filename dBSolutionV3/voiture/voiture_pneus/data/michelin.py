# -*- coding: utf-8 -*-
"""
Référentiel pneus MICHELIN (et outils communs aux autres manufacturiers : analyser, construire) (marché européen, tourisme / SUV / camionnette) : gamme, dimension,
indice de charge, indice de vitesse et marquages (XL, EV, RG, M+S, 3PMSF, ZP, homologations
constructeur : * BMW, MO/MO1 Mercedes, N0/N1 Porsche, AO Audi, T0 Tesla…).

Source : catalogue du distributeur Allopneus (pages gamme et fiches produit, consultées en
novembre 2026). ATTENTION : la liste des dimensions de chaque gamme est PARTIELLE — la page gamme
n'affiche qu'environ 30 dimensions par gamme ; les gammes non listées ici ou les dimensions
manquantes peuvent être ajoutées :
  - en complétant les blocs ci-dessous (une dimension par ligne, même format) ;
  - ou par import CSV : python manage.py create_pneus --all --csv mon_fichier.csv
    (colonnes : manufacturier;gamme;type;dimension, ex. MICHELIN;Pilot Sport 5;ete;245/40R19 98Y XL).

Format d'une ligne : "<largeur>/<série>R<jante> <charge><vitesse> [marquages…]".
type : ete, 4saisons, hiver, semi_slick (valeurs de VoiturePneus.TypePneus).
"""
import re

GAMMES = {
    "Pilot Sport 5": ("ete", """
205/40R17 84Y XL FSL
205/40R18 86Y XL
205/45R16 87W XL
205/45R17 88Y XL
205/50R16 87W
215/40R17 87Y XL
215/40R18 89Y XL FSL
215/45R18 93Y XL FSL
215/50R17 95Y XL
215/55R17 98Y XL FSL
225/40R18 92Y XL FSL
225/40R19 93Y XL FSL
225/40R19 93Y * (BMW, Mini) XL RG
225/45R17 94Y XL RG
225/45R18 95W MO (Mercedes-Benz) XL
225/45R18 95Y XL FSL
225/45R18 95Y * (BMW, Mini) XL RG
225/45R19 96Y XL FSL
225/50R16 96Y XL RG
225/50R17 98Y XL FSL
225/50R18 99Y XL
225/55R17 101Y XL FSL
235/35R19 91Y XL FSL
235/40R18 95Y XL RG
235/40R19 96Y XL FSL
235/45R17 97Y XL RG
235/45R18 98Y XL FSL
235/45R19 99Y XL FSL
235/45R20 100W MO (Mercedes-Benz) XL
255/35R20 97Y XL FSL
255/40R18 99Y XL FSL
275/35R19 100Y XL FSL
"""),
    "Pilot Sport 5 Energy": ("ete", """
215/45R20 95W XL RG
225/45R19 96H EV XL RG
235/45R18 98Y EV XL RG
235/45R21 101Y EV XL
235/55R19 105Y EV XL
245/40R20 99Y EV XL
245/45R19 102Y EV XL RG
245/45R20 103Y EV XL
255/40R20 101Y EV XL RG
255/40R21 102Y EV XL
255/45R19 104Y EV XL RG
255/45R20 105Y EV XL
255/45R21 106Y EV XL
255/50R20 109Y EV XL
265/40R20 107Y MO1 (AMG, Mercedes-Benz) XL
265/40R21 105Y EV XL
265/45R20 108Y EV XL
265/45R21 108Y EV XL RG
275/45R22 112W XL RG
275/50R20 113Y EV XL
285/45R20 112Y EV XL
295/40R20 113Y MO1 (AMG, Mercedes-Benz) XL
"""),
    "Pilot Sport 4S": ("ete", """
205/40R18 86Y XL
215/40R18 89Y XL
215/45R20 95Y XL RG
225/35R19 88Y XL
225/35R20 90Y XL ZP
225/40R18 92Y XL
225/40R19 93Y XL
225/40R19 93Y * (BMW, Mini) XL
225/45R18 95Y XL
225/45R19 96Y XL
235/30R20 88Y XL
235/35R19 91Y XL
235/35R19 91Y MO1 (AMG, Mercedes-Benz) XL
235/35R20 92Y T0 (Tesla) XL
235/40R19 96Y XL
235/40R19 96Y NA0 (Porsche) XL
235/40R20 96Y XL
235/45R20 100Y XL
245/30R19 89Y XL
245/30R20 90Y XL
245/30R20 90Y AO (Audi) XL
245/30R21 91Y XL
245/30R22 92Y XL
245/35R18 92Y XL
245/35R19 93Y * (BMW, Mini) XL
245/35R19 93Y TPC (General Motors) XL ZP
245/35R19 93Y MO1 (AMG, Mercedes-Benz) XL
245/35R19 93Y HN (Hyundai) XL
245/35R20 95Y NA0 (Porsche) XL RG
245/35R20 95Y MO (Mercedes-Benz) XL
"""),
    "Pilot Sport 4 SUV": ("ete", """
225/55R19 99V
225/60R18 100V
235/45R20 100V XL
235/65R18 110H XL
255/45R20 105W MO (Mercedes-Benz) XL
265/40R21 105Y MO1 (AMG, Mercedes-Benz) XL
265/40R22 106Y XL RG
265/60R18 110V RG
295/40R20 110Y XL
"""),
    "Pilot Sport 4": ("ete", """
235/45R18 98Y XL
"""),
    "Pilot Sport Cup 2": ("semi_slick", """
235/35R19 91Y N0 (Porsche) XL
235/40R19 96Y * (BMW, Mini) XL
245/35R19 93Y MO1 (AMG, Mercedes-Benz) XL
245/35R20 95Y N1 (Porsche) XL
245/35R20 95Y XL
255/35R19 96Y A11 (Alpine) XL
255/35R20 97Y N0 (Porsche) XL
255/35R20 97Y N1 (Porsche) XL
265/35R19 98Y MO1 (AMG, Mercedes-Benz) XL
265/35R19 98Y MO (Mercedes-Benz) XL
265/35R19 98Y XL
265/35R19 98Y N0 (Porsche) XL
265/35R20 99Y XL
275/35R19 100Y I* (BMW) XL
275/35R20 102Y N0 (Porsche) XL
275/35R21 103Y MO1 (AMG, Mercedes-Benz) XL
275/35R21 103Y ND0 (Porsche) XL
275/35R21 103Y ND1 (Porsche) XL
285/30R20 99Y MO1 (AMG, Mercedes-Benz) XL
285/30R20 99Y * (BMW, Mini) XL
285/30R20 99Y XL
285/30R20 99Y I* (BMW) XL
295/30R20 101Y N1 (Porsche) XL
295/30R20 101Y MO (Mercedes-Benz) XL
295/30R20 101Y LTS (Lotus) XL
305/30R19 102Y N0 (Porsche) XL
305/30R20 103Y N1 (Porsche) XL
305/30R20 103Y XL
"""),
    "Primacy 5": ("ete", """
195/55R16 87H EV
195/55R16 87V EV
195/55R16 91V EV XL
195/55R16 91W EV XL RG
195/55R20 95H XL RG
195/60R16 89H
195/60R16 93V XL
205/45R17 88H EV XL
205/45R17 88V EV XL
205/45R17 88W EV XL RG
205/50R17 89V EV
205/50R17 93V EV XL
205/50R17 93W EV XL RG
205/55R16 91H EV
205/55R16 91V EV
205/55R16 91W EV XL
205/55R16 94H EV XL
205/55R16 94V EV XL RG
205/55R17 91V EV
205/55R17 95V EV XL RG
205/55R17 95W EV XL
205/55R17 95Y EV XL
205/55R19 97V EV XL RG
205/60R16 92V EV
205/60R16 96H EV XL
205/60R16 96W EV XL
205/65R16 95W EV
215/40R18 89Y XL RG
215/45R17 87W RG
215/45R17 91W XL RG
215/50R17 95W RG EV XL
215/50R18 92W FRV
215/65R16 102H EV XL
225/40R18 92Y FRV XL
225/45R17 91Y RG EV
225/55R18 102V FRV XL
225/60R17 103V EV XL
235/45R18 98W EV XL FRV
235/55R19 105W EV XL FRV
"""),
    "Primacy 5 Energy": ("ete", """
205/55R16 91V EV
215/45R20 95T
215/55R17 98W
215/60R17 100H
225/45R17 94W
"""),
    "Primacy 4+": ("ete", """
185/55R16 87V XL RG
195/50R16 88V XL
215/70R16 100H
225/50R16 92W
225/55R16 99W XL
225/55R16 99Y XL
225/60R16 102W XL
235/55R17 103Y XL
235/60R17 102V
245/45R20 103W XL RG
255/50R18 106Y XL
"""),
    "Primacy 4": ("ete", """
185/60R15 84H
185/60R15 88H
185/65R15 88H
185/65R15 88T
195/55R16 87W
195/65R15 91H
195/65R15 95H XL
225/45R17 94Y
235/50R19 103V
"""),
    "e.Primacy": ("ete", """
195/55R16 91H EV XL
235/50R19 103V
"""),
    "CrossClimate 3": ("4saisons", """
195/55R16 91V 3PMSF M+S
205/45R17 88W 3PMSF M+S XL
205/50R17 93V 3PMSF M+S
205/55R16 91V 3PMSF M+S
205/55R16 91W 3PMSF M+S
205/55R16 94V 3PMSF M+S XL
205/55R17 95V 3PMSF M+S XL
205/60R16 96H 3PMSF M+S XL
205/60R16 96V 3PMSF M+S XL
215/50R17 95W 3PMSF M+S XL
215/50R18 96W M+S XL
215/55R17 98W 3PMSF M+S XL
215/60R17 96H 3PMSF M+S
215/60R17 100H 3PMSF M+S XL
215/65R17 103V 3PMSF M+S EV XL
225/45R17 94Y 3PMSF M+S XL
225/45R19 96W 3PMSF M+S EV XL
225/50R18 99W 3PMSF M+S XL
225/55R18 102V 3PMSF M+S XL
235/45R20 100V 3PMSF M+S XL
235/50R18 97V 3PMSF M+S
235/50R19 103V 3PMSF M+S XL
235/55R18 104V 3PMSF M+S XL
235/55R19 105W 3PMSF M+S XL
255/45R18 103Y 3PMSF M+S XL
"""),
    "CrossClimate 3 Sport": ("4saisons", """
205/40R18 86Y EV XL RG M+S
215/40R18 89Y EV XL RG M+S
225/40R18 92Y EV XL RG M+S
225/40R19 93Y EV XL RG M+S
235/35R19 91Y EV XL RG M+S
235/35R20 92Y EV XL RG M+S
235/40R18 95Y EV XL RG M+S
235/40R20 96Y EV XL RG M+S
235/55R20 105Y EV XL RG M+S
245/35R19 93Y EV XL RG M+S
245/35R20 95Y EV XL M+S
245/35R21 96Y EV XL M+S
245/40R18 97Y EV XL RG M+S
245/40R19 98Y EV XL RG M+S
245/40R20 99Y EV XL RG M+S
245/45R18 100Y EV XL RG M+S
245/45R19 102Y EV XL RG M+S
255/35R19 96Y EV XL RG M+S
255/35R20 97Y EV XL RG M+S
255/40R18 99Y EV XL RG M+S
255/40R19 100Y EV XL RG M+S
255/40R20 101Y EV XL RG M+S
255/45R19 104Y EV XL RG M+S
255/55R20 110Y EV XL RG M+S
265/30R19 93Y EV XL M+S
265/35R21 101Y EV XL M+S
265/40R21 105Y EV XL RG M+S
265/45R20 108Y EV XL RG M+S
275/30R21 98Y EV XL RG M+S
275/35R19 100Y EV XL RG M+S
"""),
    "CrossClimate 2": ("4saisons", """
185/60R15 84H 3PMSF M+S
185/60R15 88V 3PMSF M+S XL
185/65R15 88H 3PMSF M+S
185/65R15 92T 3PMSF M+S XL
185/65R15 92V 3PMSF M+S XL
195/55R16 87H 3PMSF M+S
195/55R16 91H 3PMSF M+S XL
195/65R15 91H 3PMSF M+S
195/65R15 95V 3PMSF M+S XL
205/55R17 95V 3PMSF M+S XL
215/55R18 99V 3PMSF M+S XL
235/50R19 103V 3PMSF M+S XL
"""),
    "CrossClimate 2 SUV": ("4saisons", """
235/50R19 103H VOL (Volvo) XL M+S 3PMSF
"""),
    "Alpin 7": ("hiver", """
175/60R16 82H 3PMSF M+S
185/65R15 88T 3PMSF M+S
185/65R15 92T 3PMSF M+S XL
195/45R17 81V 3PMSF M+S RG
195/55R16 87H 3PMSF M+S
195/55R16 91T 3PMSF M+S XL
195/55R18 93H 3PMSF M+S XL
195/55R19 94T 3PMSF M+S XL
195/55R20 95H 3PMSF M+S XL RG
195/60R16 89T 3PMSF M+S
195/60R18 96H 3PMSF M+S XL
195/65R15 91T 3PMSF M+S
195/65R15 95T 3PMSF M+S XL
205/45R17 88V 3PMSF M+S XL RG
205/50R17 93V 3PMSF M+S XL RG
205/55R16 91H 3PMSF M+S
205/55R16 91T 3PMSF M+S
205/55R16 94H 3PMSF M+S XL
205/55R17 95V 3PMSF M+S XL
205/55R19 97H 3PMSF M+S XL RG
205/60R16 92T 3PMSF M+S
205/60R16 96H 3PMSF M+S XL
215/50R17 95V 3PMSF M+S XL RG
215/50R18 96V 3PMSF M+S XL RG
215/50R19 93T 3PMSF M+S
215/55R16 93H 3PMSF M+S
215/55R16 97H 3PMSF M+S XL
215/55R17 94V 3PMSF M+S
215/55R17 98V 3PMSF M+S XL
215/55R18 99V 3PMSF M+S XL
225/55R18 102V 3PMSF M+S XL
235/55R19 105V 3PMSF M+S XL
"""),
    "Pilot Alpin 5": ("hiver", """
225/40R18 92V 3PMSF M+S XL
245/40R20 99W 3PMSF M+S XL
265/35R21 101V 3PMSF M+S XL
295/35R19 104V 3PMSF M+S RG MO1 (AMG, Mercedes-Benz) XL
"""),
    "Pilot Alpin 5 SUV": ("hiver", """
265/50R19 110H 3PMSF M+S ZP * (BMW, Mini) XL
"""),
    "Agilis CrossClimate": ("4saisons", """
185/75R16 104R C M+S 3PMSF
195/60R16 99H C M+S 3PMSF
195/65R16 104R C M+S 3PMSF
195/70R15 104T C M+S 3PMSF
195/75R16 107R C M+S 3PMSF
195/75R16 110R C M+S 3PMSF
205/65R15 102T C M+S 3PMSF
205/65R16 107T C M+S 3PMSF
205/70R15 106R C M+S 3PMSF
205/75R16 110R C M+S 3PMSF
205/75R16 113R C M+S 3PMSF
215/60R16 103T C M+S 3PMSF
215/60R17 109T C M+S 3PMSF
215/65R15 104T C M+S 3PMSF
215/65R16 106T C M+S 3PMSF
215/65R16 109T C M+S 3PMSF
215/70R15 109R C M+S 3PMSF
215/70R15 109S C M+S 3PMSF
215/75R16 113R C M+S 3PMSF
215/75R16 116R C M+S 3PMSF
225/55R17 109H C M+S 3PMSF
225/55R17 109T C M+S 3PMSF
225/60R16 105H C M+S 3PMSF
225/65R16 112R C M+S 3PMSF
225/70R15 112R C M+S 3PMSF
225/70R15 112S C M+S 3PMSF
225/75R16 118R C M+S 3PMSF
225/75R16 121R C M+S 3PMSF
235/60R17 117R C M+S 3PMSF
235/65R16 115R C M+S 3PMSF
235/65R16 121R C M+S 3PMSF
"""),
}

RE_LIGNE = re.compile(r"^(\d{3})/(\d{2})\s*Z?R\s*(\d{2})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")
RE_MOTORSPORT = re.compile(r"^(\d{3})/(\d{3})\s*(?:R|-)\s*(\d{2})\b\s*(.*)$")  # 300/680R18 ou 300/680-18 (Pirelli)
RE_SANS_INDICE = re.compile(r"^(\d{3})/(\d{2})\s*(Z?)R\s*(\d{2})\s*$")  # pneu de compétition DOT sans indice publié
RE_MOTORSPORT_CM = re.compile(r"^(\d{2})/(\d{2})\s*-\s*(\d{2})\b\s*(.*)$")  # Michelin 30/65-18 : en cm
# double indice de charge des pneus utilitaires / camionnette : « 235/85R16 120/116R » = 120 en monte simple,
# 116 en monte jumelée. L'indice de charge retenu est celui de la monte simple ; le couple est gardé en marquage.
RE_DOUBLE_INDICE = re.compile(r"(?<=\d)(\s+)(\d{2,3})/(\d{2,3})(\s*[A-Z]\b)")
RE_ZR = re.compile(r"\s\((\d{2,3})\s*([WY])\)|\s(\d{2,3})\s*\(([WY])\)")
RE_OE = re.compile(r"(?<!\S)(\*|\+|[A-Z][A-Z0-9*\-]{0,7})\s*\(([^)]+)\)")
NORMALISATION = (("RUNFLAT (R/F)", "R-F"), ("Runflat (R/F)", "R-F"), ("Runflat (ZP)", "ZP"), ("Seal Inside", "S-I"),
                 ("Rim_Guard", "RG"), ("Rim Guard", "RG"), ("ELECT+ (", "ELECT + ("),
                 ("electric fit", "EV"), ("Protection Jante", "FR"), ("Liseré Blanc", "WSW"), ("Renforcé", ""),
                 ("Adapté électrique", "EV"), ("Runflat", "R-F"), ("RFT", "R-F"), ("HRS", "R-F"),
                 ("MFS", "FR"), ("RPB", "FR"), ("noir_en_relief", ""))
MARQUES_SIMPLES = {"XL", "EV", "RG", "FSL", "FRV", "M+S", "3PMSF", "ZP", "C"}


def analyser(ligne):
    """'225/40R19 93Y * (BMW, Mini) XL RG' -> dict ; None si la ligne n'est pas une dimension."""
    ligne = ligne.strip()
    # « (99Y) » ou « 99(Y) » : indice entre parenthèses = homologué AU-DELÀ de la vitesse (ZR W > 270, ZR Y > 300 km/h)
    m_zr = RE_ZR.search(ligne)
    if m_zr:
        ligne = ligne[:m_zr.start()] + f" {m_zr.group(1) or m_zr.group(3)}{m_zr.group(2) or m_zr.group(4)} " + ligne[m_zr.end():]
    m_double = RE_DOUBLE_INDICE.search(ligne)
    if m_double:
        ligne = (ligne[:m_double.start()] + f"{m_double.group(1)}{m_double.group(2)}{m_double.group(4)}"
                 + ligne[m_double.end():] + f" {m_double.group(2)}/{m_double.group(3)}")
    m = RE_LIGNE.match(ligne)
    if not m:
        # taille routière SANS indice (pneus de compétition DOT dont le fabricant ne publie pas d'indice) :
        # la ligne doit ne contenir que la taille ; indices laissés vides.
        m = RE_SANS_INDICE.match(ligne)
        if m:
            largeur, serie, zr, jante = m.groups()
            return {"pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
                    "indice_charge": "", "indice_vitesse": "", "numero_oem": "", "homologation": "",
                    "marquages": "ZR" if zr else ""}
        # taille motorsport (pneus pluie / slicks de course) : « 300/680R18 » = largeur / diamètre extérieur (mm)
        # / jante, sans indice de charge ni de vitesse ; le diamètre est rangé dans pneus_hauteur.
        m = RE_MOTORSPORT.match(ligne)
        if m:
            largeur, diametre, jante, reste = m.groups()
        else:
            # notation Michelin motorsport « 30/65-18 » : largeur et diamètre en cm → convertis en mm (300/650R18)
            m = RE_MOTORSPORT_CM.match(ligne)
            if not m:
                return None
            largeur, diametre, jante, reste = m.groups()
            largeur, diametre = str(int(largeur) * 10), str(int(diametre) * 10)
        return {"pneus_largeur": largeur, "pneus_hauteur": diametre, "pneus_jante": jante,
                "indice_charge": "", "indice_vitesse": "", "numero_oem": "", "homologation": "",
                "marquages": " ".join(reste.split())}
    largeur, serie, jante, charge, vitesse, reste = m.groups()
    if m_zr:
        vitesse = f"ZR {vitesse}"
    for avant, apres in NORMALISATION:
        reste = reste.replace(avant, apres)
    oe = [f"{code} ({qui})" for code, qui in RE_OE.findall(reste)]
    reste_sans_oe = RE_OE.sub(" ", reste)
    marquages = [t for t in reste_sans_oe.split() if t]
    return {
        "pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
        "indice_charge": charge, "indice_vitesse": vitesse,
        "numero_oem": ", ".join(code for code, _ in RE_OE.findall(reste)) or "",
        "homologation": ", ".join(oe),
        "marquages": " ".join(dict.fromkeys(marquages)),
    }


def construire(manufacturier, gammes):
    """Liste dédoublonnée des pneus d'un manufacturier : dicts prêts pour create_pneus."""
    vus, res = set(), []
    for gamme, (type_pneus, bloc) in gammes.items():
        for ligne in bloc.strip().splitlines():
            d = analyser(ligne)
            if not d:
                continue
            nom = gamme
            jetons = d["marquages"].split()
            if "R-F" in jetons or "ZP" in jetons:
                nom += " Run Flat"            # version runflat : pneu distinct
            if "S-I" in jetons:
                nom += " Seal Inside"         # version anti-crevaison : pneu distinct
            cle = (nom, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
                   d["indice_vitesse"], d["numero_oem"])
            if cle in vus:
                continue
            vus.add(cle)
            res.append({"manufacturier": manufacturier, "nom_type": nom[:50], "type_pneus": type_pneus, **d})
    return res


def pneus_michelin():
    return construire("MICHELIN", GAMMES)
