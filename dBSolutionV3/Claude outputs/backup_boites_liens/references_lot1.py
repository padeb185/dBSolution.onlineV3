# -*- coding: utf-8 -*-
"""
Références RÉELLES de boîtes de vitesses (fabricant + famille) substituées aux boîtes génériques de boites_auto.py
(« BVA 8 rapports », « Steptronic 6 rapports », « EAT8 8 rapports »…) quand l'attribution est documentée.

Chaque règle : marque(s) + nom générique produit par les règles + époque (+ modèle / couple moteur) → (fabricant, famille).
Le remplacement est 1 pour 1 : sans règle applicable, la boîte générique est conservée.
Sources (consultées le 12 décembre 2026) :
  - ZF 8HP / 6HP / 5HP : Wikipedia « ZF 8HP transmission », « ZF 6HP transmission », listes d'applications ;
    autodoc (ZF 5HP19 / 5HP24 : Audi A4/A6/A8, BMW E38/E39/E46, X5 E53) ;
  - VW DSG : Wikipedia « Direct-shift gearbox » (DQ250 2003, DQ200 2008 ≤ 250 Nm, 1,7 L) ; gearboxlist (DQ250 7,2 L,
    DQ381 depuis 2017) ; Ross-Tech (codes 0CW / 0D9) ;
  - Mercedes : Wikipedia 7G-Tronic (722.9, 2003-2020), 9G-Tronic (725.0, 2013), liste Daimler (7G-DCT 724.0, 350 Nm) ;
  - PSA : fiches-auto.fr (EAT6 et EAT8 Aisin), gearboxlist (Aisin TF-71SC = EAT6 ; AMN8 = EAT8 2.0 BlueHDi),
    Sustainera (ATN8 / 8G30 300 Nm, AMN8 450 Nm ; AT6 300 Nm / AM6 450 Nm) ; AL4 / DP0 210 Nm max
    (formation Citroën, gearboxlist) ;
  - Getrag : Wikipedia « Getrag » (6DCT250, 6DCT450 PowerShift, 7DCT300 Renault EDC), gearboxlist (6DCT250 = Renault DC4
    et Ford DPS6 ; DPS6 ≤ 250 Nm, 2010-2018) ; go4trans (6DCT250 jusqu'à 280 Nm, Renault Clio / Mégane 1.5 dCi).
Les quantités d'huile ne sont renseignées que lorsqu'une source les donne ; le reste reprend la boîte générique (indicatif).
"""
import re

VAG = {"Volkswagen", "Audi", "Audi RS", "Audi S", "SEAT", "Cupra", "Skoda"}
PSA_OPEL = {"Peugeot", "Peugeot Sport", "Citroën", "Citroën Sport", "DS Automobiles", "Opel", "Opel OPC", "Vauxhall"}
RENAULT = {"Renault", "Renault RS", "Dacia"}
FORD = {"Ford"}
MERCEDES = {"Mercedes-Benz", "Mercedes-AMG", "AMG", "Brabus", "Maybach"}
BMW_PROPULSION = {"BMW", "BMW M", "Alpina"}            # MINI et BMW traction : boîtes Aisin, non traitées ici
JLR = {"Jaguar", "Jaguar R", "Land Rover", "Range Rover"}
ROLLS_BENTLEY = {"Rolls-Royce", "Bentley"}

RE_BMW_TRACTION = re.compile(r"\b(F39|F4\d|F5\d|U0\d|U1\d|U2\d)\b|active tourer|gran tourer", re.I)
RE_AUDI_LONGI = re.compile(r"\b(A[4-8]|Q[5-8]|S[4-8]|SQ[5-8]|RS ?[4-7]|RS ?Q8|allroad)\b", re.I)
RE_MB_TRANSVERSAL = re.compile(r"classe [AB]\b|\bCLA\b|\bGLA\b|\bGLB\b|\bW17[67]\b|\bW24[67]\b|\bC11[78]\b|"
                               r"\bX11[78]\b|\bH24[37]\b|\bX156\b", re.I)
RE_JLR_TRANSVERSAL = re.compile(r"evoque|discovery sport|e-pace|freelander|x-type", re.I)

# Caractéristiques propres aux références (complètent celles de la boîte générique remplacée)
REFERENCES = {
    ("ZF", "8HP"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_ZF_LIFEGUARD",
                        remarques="ZF 8HP, 8 rapports, moteur longitudinal (depuis 2008) ; variantes selon couple : "
                                  "8HP45/50/51 (≈ 450-500 Nm), 8HP55/65 (Audi), 8HP70/75/76, 8HP90/95 ; "
                                  "huile ZF Lifeguard 8. Source : Wikipedia « ZF 8HP transmission », ZF Aftermarket"),
    ("ZF", "6HP"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_ZF_LIFEGUARD",
                        remarques="ZF 6HP, 6 rapports, moteur longitudinal (2000-2013) ; variantes 6HP19/21 (≈ 400 Nm), "
                                  "6HP26/28 (600 Nm), 6HP32 ; huile ZF Lifeguard 6. Source : Wikipedia « ZF 6HP transmission »"),
    ("ZF", "5HP"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=5, qualite_huile="ATF_ZF_LIFEGUARD",
                        remarques="ZF 5HP, 5 rapports (1995-2005 environ) ; 5HP19 (350 Nm), 5HP24 (440 Nm). "
                                  "Source : autodoc, tableau des boîtes ZF HP"),
    ("Volkswagen", "DSG DQ200"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="VAG_DSG_DQ200",
                                      quantite_huile_l=1.7,
                                      remarques="DSG 7 rapports à double embrayage SEC, transversal, couple max 250 Nm "
                                                "(codes 0AM / 0CW), depuis 2008. Source : Wikipedia « Direct-shift gearbox », Ross-Tech"),
    ("Volkswagen", "DSG DQ250"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=6, qualite_huile="VAG_DSG_DQ250",
                                      quantite_huile_l=7.2,
                                      remarques="DSG 6 rapports à double embrayage humide, transversal, ≈ 350 Nm "
                                                "(codes 02E / 0D9), depuis 2003. Source : Wikipedia, gearboxlist"),
    ("Volkswagen", "DSG DQ381"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="VAG_DSG_DQ381",
                                      remarques="DSG 7 rapports à double embrayage humide, transversal (successeur de la "
                                                "DQ250 sur 2.0 TSI / TDI), depuis 2017. Source : gearboxlist, Actronics"),
    ("Mercedes-Benz", "7G-Tronic (722.9)"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_MBV236",
                                                 remarques="7G-Tronic / 7G-Tronic Plus, type 722.9 (NAG2), 2003-2020 ; "
                                                           "versions AMG Speedshift MCT. Source : Wikipedia « 7G-Tronic »"),
    ("Mercedes-Benz", "9G-Tronic (725.0)"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=9, qualite_huile="ATF_MBV236",
                                                 remarques="9G-Tronic, type 725.0 (NAG3), depuis 2013 (E 350 BlueTEC) ; "
                                                           "AMG MCT 9G. Source : Wikipedia « 9G-Tronic »"),
    ("Mercedes-Benz", "7G-DCT (724.0)"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_DCT",
                                              remarques="7G-DCT, type 724.0, double embrayage transversal (classes A, B, CLA, "
                                                        "GLA), 350 Nm, depuis 2011. Source : liste des boîtes Daimler, NHTSA"),
    ("Aisin", "EAT8 ATN8 (AWF8G30)"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_AISIN",
                                           remarques="EAT8 « faible couple » ATN8 / Aisin AWF8G30, ≈ 300 Nm, depuis 2017. "
                                                     "Source : Sustainera, fiches-auto.fr"),
    ("Aisin", "EAT8 AMN8"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_AISIN",
                                 remarques="EAT8 « fort couple » AMN8, ≈ 450 Nm (2.0 BlueHDi), depuis 2017. "
                                           "Source : gearboxlist, Sustainera"),
    ("Aisin", "EAT6 AT6 (TF-71SC)"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_AISIN",
                                          remarques="EAT6 « faible couple » AT6 / Aisin TF-71SC, ≈ 300 Nm, depuis 2013. "
                                                    "Source : gearboxlist, Sustainera"),
    ("Aisin", "EAT6 AM6"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_AISIN",
                                remarques="EAT6 « fort couple » AM6, ≈ 450 Nm. Source : Sustainera"),
    ("PSA / Renault", "AL4 (DPO)"): dict(type_de_boite="AUTOMATIQUE", nombre_rapport=4,
                                         remarques="Boîte automatique 4 rapports AL4 (PSA) / DP0 (Renault), 1998-2011, "
                                                   "couple maximal 210 Nm. Source : formation technique Citroën « Presentation "
                                                   "of the AL4 automatic transmission », gearboxlist"),
    ("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_DCT",
                                                    remarques="Getrag 6DCT250, double embrayage SEC, ≈ 250 Nm, depuis 2010 ; "
                                                              "« EDC6 / DC4 » chez Renault, « PowerShift DPS6 » chez Ford. "
                                                              "Source : Wikipedia « Getrag », gearboxlist"),
    ("Getrag", "6DCT450 (PowerShift MPS6 / EDC DW6)"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=6,
                                                            qualite_huile="ATF_DCT",
                                                            remarques="Getrag 6DCT450, double embrayage humide (2008-2016) ; "
                                                                      "Ford PowerShift MPS6, Volvo, Renault EDC (DW6). "
                                                                      "Source : Wikipedia « Getrag », gearboxlist"),
    ("Getrag", "7DCT300 (EDC7)"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_DCT",
                                       remarques="Getrag 7DCT300, double embrayage humide, depuis 2015 ; Renault EDC 7 rapports. "
                                                 "Source : Wikipedia « Getrag », gearboxlist"),
}


def _texte(d):
    return f"{d.get('modele') or ''} {d.get('generation') or ''} {d.get('variante') or ''}"


def raffiner(marque, d, eng, nom, annee):
    """(fabricant, famille) réelle remplaçant la boîte générique « nom », ou None."""
    couple = max((e.get("couple_nm") or 0 for e in eng), default=0)
    texte = _texte(d)

    if marque in VAG:
        if re.search(r"crafter|transporter|multivan|caravelle|california|amarok", texte, re.I):
            return None   # utilitaires : boîtes non traitées ici
        if nom == "DSG 7 rapports (DQ200)":
            # DQ200 limitée à 250 Nm : au-delà, DSG humide (DQ250 puis DQ381 depuis 2017)
            if couple > 250:
                return ("Volkswagen", "DSG DQ381" if annee >= 2017 else "DSG DQ250")
            return ("Volkswagen", "DSG DQ200")
        if nom == "DSG 6 rapports (DQ250)":
            return ("Volkswagen", "DSG DQ250")
        if nom == "DSG 7 rapports (DQ381)":
            return ("Volkswagen", "DSG DQ381" if annee >= 2017 else "DSG DQ250")
        m = re.fullmatch(r"Tiptronic (\d) rapports", nom)
        if m:
            n = int(m.group(1))
            if marque == "Volkswagen" and re.search(r"touareg", texte, re.I) and n == 6 and 2003 <= annee < 2011:
                return ("ZF", "6HP")
            if marque.startswith("Audi") and RE_AUDI_LONGI.search(texte):
                if n == 8 and annee >= 2010:
                    return ("ZF", "8HP")
                if n == 6 and 2004 <= annee < 2011:
                    return ("ZF", "6HP")
                if n == 5 and 1995 <= annee < 2005:
                    return ("ZF", "5HP")
        return None

    if marque in BMW_PROPULSION and not RE_BMW_TRACTION.search(texte):
        m = re.fullmatch(r"Steptronic (\d) rapports", nom)
        if m:
            n = int(m.group(1))
            # 4 cylindres essence des années 2000 : boîtes GM (5L40 / 6L45), non traitées
            quatre_ess = any(e.get("nombre_cylindres") == 4 and e.get("carburant") == "ESS" for e in eng)
            if n == 8 and annee >= 2009:
                return ("ZF", "8HP")
            if n == 6 and 2001 <= annee < 2010 and not quatre_ess:
                return ("ZF", "6HP")
            six_cyl = all((e.get("nombre_cylindres") or 0) >= 6 for e in eng) and eng
            if n == 5 and 1996 <= annee < 2002 and six_cyl and re.search(r"\b(E38|E39|E46|E53|E85)\b", texte):
                return ("ZF", "5HP")   # applications ZF 5HP19 / 5HP24 citées par la source
        return None

    if marque in MERCEDES:
        if re.search(r"\bAMG GT\b|\bGT\b.*C19\d|\bSLS\b|\bSLR\b|C190|C192|X290", f"{marque} {texte}"):
            return None   # AMG GT / SLS : boîte transaxle à double embrayage, non traitée
        if nom == "7G-DCT 7 rapports":
            # transversales uniquement (classes A, B, CLA, GLA, GLB)
            return ("Mercedes-Benz", "7G-DCT (724.0)") if RE_MB_TRANSVERSAL.search(texte) else None
        return {"7G-Tronic 7 rapports": ("Mercedes-Benz", "7G-Tronic (722.9)"),
                "9G-Tronic 9 rapports": ("Mercedes-Benz", "9G-Tronic (725.0)")}.get(nom)

    if marque in PSA_OPEL:
        if nom == "EAT8 8 rapports" and annee >= 2017:
            return ("Aisin", "EAT8 ATN8 (AWF8G30)" if couple and couple <= 300 else "EAT8 AMN8") if couple else None
        if nom == "EAT6 6 rapports" and annee >= 2013:
            return ("Aisin", "EAT6 AT6 (TF-71SC)" if couple <= 300 else "EAT6 AM6") if couple else None
        if nom == "AL4 4 rapports" and couple and couple <= 210:   # AL4 : 210 Nm maximum
            return ("PSA / Renault", "AL4 (DPO)")
        return None

    if marque in RENAULT:
        if nom == "EDC 6 rapports" and annee >= 2010 and couple:
            # 6DCT250 jusqu'à ≈ 280 Nm chez Renault (go4trans : Clio / Mégane 1.5 dCi)
            return ("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)" if couple <= 280 else "6DCT450 (PowerShift MPS6 / EDC DW6)")
        if nom == "EDC 7 rapports" and annee >= 2015 and couple and couple <= 300:
            return ("Getrag", "7DCT300 (EDC7)")
        return None

    if marque in FORD and nom == "Powershift 6 rapports" and couple:
        return ("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)" if couple <= 250 else "6DCT450 (PowerShift MPS6 / EDC DW6)")

    if marque in {"Alfa Romeo"} and nom == "BVA 8 rapports" and re.search(r"giulia|stelvio", texte, re.I) \
            and annee >= 2015:
        return ("ZF", "8HP")
    if marque == "Maserati" and nom == "BVA 8 rapports" and re.search(r"ghibli|quattroporte|levante", texte, re.I) \
            and annee >= 2013:
        return ("ZF", "8HP")
    if marque in JLR and not RE_JLR_TRANSVERSAL.search(texte):
        if nom == "BVA 8 rapports" and annee >= 2010:
            return ("ZF", "8HP")
        if nom == "BVA 6 rapports" and 2003 <= annee < 2010:
            return ("ZF", "6HP")
    if marque in ROLLS_BENTLEY:
        if nom == "BVA 8 rapports" and annee >= 2010:
            return ("ZF", "8HP")
        if nom == "BVA 6 rapports" and 2003 <= annee < 2013:
            return ("ZF", "6HP")
    return None
