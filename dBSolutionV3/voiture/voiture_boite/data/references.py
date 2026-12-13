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
  - lot 2 : Wikipedia « AWF8F35 », « AWTF-80 SC », « ZF 9HP transmission », « Geartronic » ; MotoringFile (MINI
    GA6F21WA 2005-2018, 7 rapports DCT 2018) ; BMW Group PressClub ; gearboxlist (TF-80SC, TF-72SC, 9HP48) ;
    Gears Magazine et go4trans (Hyundai D7GF1 / D7UF1) ;
  - lot 3 : Wikipedia « FPT C635 DDCT transmission », « List of Jatco transmissions », « Toyota K CVT transmission » ;
    gearboxlist (C635 DDCT, JF015E 160 Nm, JF016E, JF017E 380 Nm) ; autodoc (Xtronic : JF011E / JF016E 250 Nm) ;
    Toyota Global (Direct Shift-CVT) ; Toyota-club (K114, K313, K120) ;
  - lot 4 (manuelles) : frenchcarforum (MA / BE), 306gti6 (MA 160 Nm, ML6C), 205gtidrivers (BE4 ≈ 250 Nm), Valeo,
    LuK GearBOX (JH3), avtotachki (JH3 ≤ 1,6 L / 160 Nm, TL4 < 260 Nm) ;
  - lot 5 : gearboxlist (VW MQ200 / MQ250 / MQ350), FCP Euro, Darkside Developments ; TorqueFlite 8 :
    Stellantis Media, bulletins Chrysler (NHTSA), Wards Auto, Diesel Hub, Autobytel, Jalopnik, Edmunds ;
  - lot 6 : gearboxlist (Aisin TR-60SN / AL750, TR-80SD ; Opel F13, F17, M32), go4trans, Puma Power Tuning,
    z22se.co.uk, Courtenay Sport, opelbook (Vectra B : F13 / F15 / F17 / F18) ; Cayenne 9Y : dossier technique Porsche (Tiptronic S 8 rapports), documentation
    Porsche « ZF Friedrichshafen » (NHTSA), bulletin « 8HP65AX » ;
  - lot 7 : gearboxlist (Ford IB5, MTX75, IB6, B6 Plus, MMT6 ; Honda SWRA, SE5A, SLYA, MCKA, BRGA) ;
  - lot 8 : Wikipedia « ZF S6-37 transmission » / « ZF S6-53 transmission » (BMW), Leebmann24 (huile MTF LT) ;
  - lot 9 : fiche PSA Powertrain « MB6 » (250 Nm), notice Peugeot 208 (EB2ADT + MB6) ;
  - lot 10 : gearboxlist (Renault JR5, TL4, ND4, TL8 ; Mercedes 716.6, 711.6) ;
  - lot 11 : gearboxlist (Hyundai-Kia M6CF1, M6CF3, M6CF4, M6GF1, M6GF2) ;
  - lot 12 : gearboxlist (Fiat C510, C514, C635 ; Opel M32 = C544 chez Fiat) ;
  - lot 13 : gearboxlist (Ford M66 ; listes Volvo de IB5 / MTX75 / MMT6) ;
  - lot 16 : DP0 Renault (même référence que l'AL4) ; MINI : MotoringFile (historique des boîtes MINI), MiniMania ;
  - lot 17 : gearboxlist (GM 6T40, 6T45, 6L80 ; Ford 6R80, 10R80, 6F35) ;
  - lot 18 : gearboxlist (Hyundai-Kia A4CF1, A6GF1, A6MF1, A6MF2, A6LF1, A6LF2 ; Mercedes 722.6) ;
  - lot 19 : gearboxlist (Audi DL501, Multitronic 01J ; S tronic transversales = DSG DQ200 / DQ250 / DQ381) ;
    Porsche PDK : gearboxlist (ZF 7DT45, 7DT70), just-auto (programme ZF 7DT), BRR Performance, CarAdvice (8DT) ;
  - lot 20 : gearboxlist (VW DQ400E, 01M, MQ100 ; Renault AD4) ;
  - lot 21 : gearboxlist (Toyota K310, K410, K411 ; Aisin U341E ; Renault PK4, PK6, ND8 ; Mercedes 8G-DCT 724.1),
    bulletin Mercedes-Benz 724.1 (NHTSA) ; BMW hybrides 8HP : Turner Motorsport, FCP Euro (ZF Lifeguard Hybrid) ;
  - lot 22 : gearboxlist « ZF 9HP48 » (948TE FCA, Honda) ; TorqueFlite 850RE / 8HP75 : Quadratec, Pickup Truck Talk,
    reman-transmission, gearboxlist « ZF 8HP75 », bulletins Stellantis (NHTSA) ; gearboxlist « TF-80SC » (AM6 PSA,
    AF40-6 Opel) et « TF-81SC » (Ford AWF21, Mazda AW6A-EL, Freelander 2) ;
  - lot 23 : gearboxlist (Mazda FW6A-EL, GW6A-EL, EW6A-EL, SJ6A-EL, F4A-EL, MM8AX-EC ; Subaru TR580, TR690 ;
    Ford 6R80 / 10R80 pour Ranger et Mustang) ;
  - lot 24 : gearboxlist (Aisin U660E, A750E, AB60E, AC60E ; GM 6L50) ;
  - lot 25 : Porsche manuelles : Total 911, Pelican Parts, Rennlist, Design911, Stuttcars, Eurospares ;
  - lot 27 : gearboxlist (GM 9T50, 9T65, 8L45, 8L90, 10L80) ;
  - lot 28 : gearboxlist (Mercedes 722.7 ; ZF 5HP19 « 01V » / « 5HP19HL » ; TF-80SC Saab 9-3) ;
  - lot 29 : gearboxlist (Aisin TG-81SC, TG-81SD) ; Volvo (manuel XC40 Recharge : DCT 7), Auto Express (XC40 B3),
    openers.jp (XC40 B4 2020 : 8 rapports), CarExpert / CarAdvice (B4 2023 : DCT 7) ;
  - lot 30 : MINI CVT ZF VT1F (R50 / R52 One et Cooper) : MiniMania (boîte de remplacement, pièces internes),
    MotoringFile (historique des boîtes MINI), go4trans « VT1-27 » (couple, quantité d'huile).
Les quantités d'huile ne sont renseignées que lorsqu'une source les donne ; le reste reprend la boîte générique (indicatif).
"""
import re

VAG = {"Volkswagen", "Audi", "Audi RS", "Audi S", "SEAT", "Cupra", "Skoda"}
PSA_OPEL = {"Peugeot", "Peugeot Sport", "Citroën", "Citroën Sport", "DS Automobiles", "Opel", "Opel OPC", "Vauxhall"}
RENAULT = {"Renault", "Renault RS", "Dacia"}
FORD = {"Ford"}
MERCEDES = {"Mercedes-Benz", "Mercedes-AMG", "AMG", "Brabus", "Maybach"}
BMW_PROPULSION = {"BMW", "BMW M", "Alpina"}            # MINI et BMW traction : règles dédiées (Aisin / Getrag)
JLR = {"Jaguar", "Jaguar R", "Land Rover", "Range Rover"}
ROLLS_BENTLEY = {"Rolls-Royce", "Bentley"}

RE_BMW_TRACTION = re.compile(r"\b(F39|F4\d|F5\d|U0\d|U1\d|U2\d)\b|active tourer|gran tourer", re.I)
RE_AUDI_LONGI = re.compile(r"\b(A[4-8]|Q[5-8]|S[4-8]|SQ[5-8]|RS ?[4-7]|RS ?Q8|allroad)\b", re.I)
# modèles PSA produits par / avec d'autres constructeurs (boîtes Fiat, Toyota, Mitsubishi)
RE_PSA_SOUS_TRAITES = re.compile(r"\b(nemo|bipper|c1|107|108|boxer|jumper|relay|c-zero|ion|4007|4008|c-crosser|"
                                 r"c4 aircross|c-elys[eé]e|301)\b", re.I)
# versions explicitement automatiques ou hybrides : pas de boîte manuelle réelle à attribuer
RE_AUTO_SEULE = re.compile(r"\bEAT\d|\bEDC\b|\bBVA\b|automati|hybrid", re.I)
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
    ("Getrag", "7DCT300"): dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_DCT",
                                remarques="Getrag 7DCT300, double embrayage humide, depuis 2015 ; Renault « EDC » 7 rapports, "
                                          "MINI / BMW traction « Steptronic à double embrayage » depuis 2018, Ford Fiesta / Puma. "
                                          "Source : Wikipedia « Getrag », gearboxlist, BMW Group PressClub"),
    ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_AISIN",
        remarques="Aisin AWF8F35/45, 8 rapports, moteur transversal, depuis 2013 ; appelée GA8F22AW (BMW / MINI), "
                  "TG-81SC (Volvo), AQ450 (VW). Source : Wikipedia « AWF8F35 », gearboxlist"),
    ("Aisin", "GA6F21 (6 rapports)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_AISIN",
        remarques="Aisin 6 rapports transversale de MINI (GA6F21WA, base TF-60SN, 2005-2018) et BMW / MINI F (GA6F21AW, "
                  "TF-72SC). Source : MotoringFile, gearboxlist"),
    ("Aisin", "TF-80SC (6 rapports)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_AISIN",
        remarques="Aisin TF-80SC (AWTF-80 SC), 6 rapports transversale, jusqu'à ≈ 440-450 Nm ; Volvo « Geartronic » "
                  "2005-2018 (C30, S40, V50, S60, V70, S80, XC60, XC70, XC90), PSA AM6. Source : Wikipedia « AWTF-80 SC », "
                  "gearboxlist"),
    ("ZF", "9HP"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=9, qualite_huile="ATF_ZF_LIFEGUARD",
        remarques="ZF 9HP (9HP28 / 9HP48, « 948TE » chez FCA), 9 rapports, moteur transversal, depuis 2013 ; "
                  "Range Rover Evoque, Discovery Sport, Jaguar E-Pace, Jeep, Fiat 500X. Source : Wikipedia « ZF 9HP », gearboxlist"),
    ("FPT", "C635 DDCT (TCT)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=6, qualite_huile="ALFA_TCT",
        remarques="FPT C635 DDCT, double embrayage SEC 6 rapports (« TCT » Alfa Romeo / Fiat), jusqu'à 350 Nm, "
                  "depuis 2010 (MiTo, Giulietta, 4C, 500L, 500X, Tipo, Renegade, Compass). "
                  "Source : Wikipedia « FPT C635 DDCT », gearboxlist"),
    ("Jatco", "CVT7 JF015E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_NISSAN",
        remarques="Jatco JF015E (CVT7 / RE0F11A) avec boîte auxiliaire 2 rapports, ≈ 160 Nm, depuis 2010 "
                  "(Micra, Juke, Note, Qashqai J11 petits moteurs). Source : gearboxlist, go4trans"),
    ("Jatco", "CVT JF011E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_NISSAN",
        remarques="Jatco JF011E (RE0F10A), ≈ 250 Nm, depuis 2005 (Qashqai J10, X-Trail T31, Renault Koleos, "
                  "Mitsubishi Outlander / Lancer). Source : autodoc (Xtronic), Wikipedia « Jatco »"),
    ("Jatco", "CVT8 JF016E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_NISSAN",
        remarques="Jatco JF016E (CVT8 / RE0F10D, F), ≈ 250 Nm, depuis 2012 (Qashqai J11, X-Trail T32, Juke 1.6 DIG-T, "
                  "Renault Arkana, Koleos 2). Source : autodoc, gearboxlist"),
    ("Jatco", "CVT8 JF017E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_NISSAN",
        remarques="Jatco JF017E (CVT8 / RE0F10E, G), jusqu'à 380 Nm, depuis 2012 (V6 et diesels : X-Trail T32, "
                  "Koleos 2, Murano). Source : autodoc, gearboxlist"),
    ("Jatco", "CVT-X JF022E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_NISSAN",
        remarques="Jatco CVT-X JF022E, 330 Nm (Nissan Qashqai et X-Trail 2021, Mitsubishi Outlander 2022, Renault Austral). "
                  "Source : Wikipedia « List of Jatco transmissions »"),
    ("Toyota", "Direct Shift-CVT K120"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT",
        remarques="Toyota K120 « Direct Shift-CVT » avec rapport de démarrage mécanique, moteur 2.0 Dynamic Force (M20A), "
                  "production depuis octobre 2018 (Corolla E210, RAV4 XA50, C-HR, Camry). Source : Wikipedia « Toyota K CVT », "
                  "Toyota Global"),
    ("Toyota", "CVT K114"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT",
        remarques="Toyota K114, CVT pour moteur 2.0 3ZR (RAV4, C-HR, Avensis), depuis 2013. Source : Toyota-club, Wikipedia"),
    ("Toyota", "CVT K313"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT",
        remarques="Toyota K313 (base Aisin AW AWFCX18), CVT pour moteurs 1.8 2ZR et 1.2 8NR (Corolla, Auris, Avensis, "
                  "Verso, C-HR), depuis 2013. Source : Toyota-club"),
    ("Toyota", "CVT K111"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT",
        remarques="Toyota K111 (2004), CVT pour moteurs 2.0 à 2.5 (RAV4 2005-2011, Corolla E140 2.0, Estima). "
                  "Source : Wikipedia « Toyota K CVT »"),
    ("PSA", "MA/5"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80",
        remarques="Boîte manuelle PSA MA 5 rapports (usine de Metz-Borny, depuis 1986), couple maximal 160 Nm, associée "
                  "aux petits moteurs TU / DV (0,9 à 1,6 L). Source : frenchcarforum (types de boîtes PSA), 306gti6, LuK"),
    ("PSA", "BE4/5"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80",
        remarques="Boîte manuelle PSA BE4 5 rapports (« BE4/5 »), jusqu'à ≈ 250 Nm, moteurs XU / EW / DW / DV 1.6 HDi "
                  "(ex. Berlingo 1.6 HDi 90). Source : frenchcarforum, 205gtidrivers, catalogue Valeo"),
    ("PSA", "ML6C"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80",
        remarques="Boîte manuelle PSA ML6C 6 rapports (gros couples : 2.2 HDi, V6 ; Peugeot 407). Source : 306gti6, "
                  "fiches techniques Citroën C5 (famille ML)"),
    ("Renault", "JH3"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80",
        remarques="Boîte manuelle Renault JH3 5 rapports (depuis 2001), moteurs jusqu'à 1,6 L et 160 Nm ; Clio, Mégane, "
                  "Scénic, Twingo, Kangoo, Dacia Logan / Sandero. Source : avtotachki, LuK GearBOX, catalogue Valeo"),
    ("Volkswagen", "MQ200 (02T / 0AJ)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80", quantite_huile_l=2.0,
        remarques="Boîte manuelle VW MQ200, 5 ou 6 rapports (codes 02T / 0AJ), depuis 1996, moteur transversal, "
                  "couple max 200 Nm ; huile VW G 055 512 A2 (norme TL 525 12), 2,0 L. Source : gearboxlist « MQ200 », "
                  "Fuchs (huiles 75W-80 homologuées TL 525 12)"),
    ("Volkswagen", "MQ250 (02R / 02S)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.1,
        remarques="Boîte manuelle VW MQ250, 5 ou 6 rapports (codes 02R / 02S), depuis 2003, moteur transversal, "
                  "couple max 250 Nm ; huile VW G 055 512 A2, 2,1 L. Source : gearboxlist « MQ250 », FCP Euro"),
    ("Volkswagen", "MQ350 (02M / 02Q)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.3,
        remarques="Boîte manuelle VW MQ350, 6 rapports (codes 02M puis 02Q / 0FB), depuis 1997 ; prévue pour 320 Nm, "
                  "jusqu'à 400 Nm pour les dernières versions ; huile VW G 055 512 A2, 2,3 L. Source : gearboxlist "
                  "« MQ350 », FCP Euro, Darkside Developments"),
    ("Chrysler", "TorqueFlite 8 (8HP45 / 845RE)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_ZF_LIFEGUARD",
        remarques="TorqueFlite 8 rapports, ZF 8HP45 puis 845RE construite sous licence ZF à Kokomo (Indiana) ; "
                  "V6 3.6 Pentastar : Chrysler 300 et Dodge Charger depuis 2012, puis Grand Cherokee, Durango, "
                  "Ram 1500, Challenger. Source : Stellantis Media, bulletins Chrysler (NHTSA), Wards Auto"),
    ("Chrysler", "TorqueFlite 8 (8HP70)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_ZF_LIFEGUARD",
        remarques="TorqueFlite 8HP70 (ZF 8HP70 sous licence) : V8 HEMI 5.7 / 6.4 et V6 3.0 EcoDiesel (Ram 1500, "
                  "Grand Cherokee, Durango ; Charger / Challenger HEMI depuis 2015). Source : Stellantis Media, "
                  "Diesel Hub, Autobytel, Jalopnik"),
    ("Chrysler", "TorqueFlite 8 (8HP90)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_ZF_LIFEGUARD",
        remarques="TorqueFlite 8HP90, la plus robuste de la famille : V8 HEMI 6.2 compresseur (Hellcat) depuis 2015. "
                  "Source : Stellantis Media, Edmunds, Jalopnik"),
    ("Aisin", "TR-60SN (09D)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_AISIN",
        remarques="Aisin TR-60SN, 6 rapports, moteur longitudinal, désignation VAG 09D / AL750 (2001-2011) : "
                  "Porsche Cayenne 9PA, VW Touareg 7L, Audi Q7 4L (2005-2010) ; huile Aisin ATF type IV. "
                  "Source : gearboxlist « TR-60SN » et « AL750 », go4trans"),
    ("Aisin", "TR-80SD (0C8)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_AISIN",
        remarques="Aisin TR-80SD, 8 rapports, désignation VAG 0C8 / AL1000-8A (2010-2018) : Audi Q7 4L (2010-2015), "
                  "Porsche Cayenne 92A (2010-2017), VW Touareg 7P (2010-2018). Source : gearboxlist « TR-80SD », "
                  "go4trans, Puma Power Tuning"),
    ("Opel", "F13"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.6,
        remarques="Boîte manuelle Opel F13 (4 puis 5 rapports), couple max 130 Nm, moteurs jusqu'à 1,7 L ; "
                  "huile API GL-4 SAE 75W-85, 1,6 L. Source : gearboxlist « Opel F13 », Easytronic (F13 MTA)"),
    ("Opel", "F17 / F17+"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.6,
        remarques="Boîte manuelle Opel F17, 5 rapports, couple max 170 Nm (F17+ renforcée : 200 Nm), moteurs jusqu'à "
                  "2,0 L ; huile API GL-4 SAE 75W-85, 1,6 L. Source : gearboxlist « Opel F17 »"),
    ("Opel", "M32"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=2.4,
        remarques="Boîte manuelle GM / Opel M32, 6 rapports (depuis 2004), couple max 320 Nm, moteurs jusqu'à 3,0 L ; "
                  "huile API GL-4 SAE 75W-85, 2,4 L (même huile que F13 / F17 / F40). Source : gearboxlist « Opel M32 », "
                  "z22se.co.uk, Courtenay Sport"),
    ("Ford", "IB5"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="CONSTRUCTEUR", quantite_huile_l=2.3,
        remarques="Boîte manuelle Ford IB5, 5 rapports, couple max 185 Nm, moteurs jusqu'à 1,8 L ; huile Ford "
                  "WSD-M2C200-C, 2,3 L. Source : gearboxlist « Ford IB5 »"),
    ("Ford", "MTX75"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W", quantite_huile_l=2.0,
        remarques="Boîte manuelle Ford MTX75, 5 rapports, couple max 240 Nm, moteurs jusqu'à 2,5 L ; huile API GL-4 "
                  "SAE 75W, 2,0 L. Source : gearboxlist « Ford MTX75 »"),
    ("Ford", "IB6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.8,
        remarques="Boîte manuelle Ford IB6, 6 rapports, couple max 285 Nm, moteurs turbo jusqu'à 1,6 L ; huile Ford "
                  "WSS-M2C200-D2, 1,8 L. Source : gearboxlist « Ford IB6 »"),
    ("Ford", "B6 Plus"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.67,
        remarques="Boîte manuelle Ford B6 Plus, 6 rapports, couple max 350 Nm, moteurs turbo jusqu'à 1,5 L ; huile Ford "
                  "WSS-M2C200-E1, 1,67 L. Source : gearboxlist « Ford B6 Plus »"),
    ("Ford", "MMT6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.89,
        remarques="Boîte manuelle Ford MMT6, 6 rapports, couple max 400 Nm, moteurs jusqu'à 2,5 L ; huile Ford "
                  "WSS-M2C200-D2, 1,89 L. Source : gearboxlist « Ford MMT6 »"),
    ("Honda", "CVT SWRA"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=5.4,
        remarques="CVT Honda SWRA (2001-2008), Jazz / Fit GD 1.3-1.5, couple max 145 Nm ; Honda Multi Matic Fluid, "
                  "5,4 L. Source : gearboxlist « Honda SWRA »"),
    ("Honda", "CVT SE5A"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=5.6,
        remarques="CVT Honda SE5A (2007-2014), Jazz / Fit GE 1.3-1.5, couple max 145 Nm ; Honda Multi Matic Fluid, "
                  "5,6 L. Source : gearboxlist « Honda SE5A »"),
    ("Honda", "CVT SLYA"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=5.6,
        remarques="CVT Honda SLYA (2001-2005), Civic 7 1.7 D17A, couple max 155 Nm ; Honda Multi Matic Fluid, 5,6 L. "
                  "Source : gearboxlist « Honda SLYA »"),
    ("Honda", "CVT MCKA"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR",
        remarques="CVT Honda MCKA (2015-2021), Civic 10 1.5 VTEC Turbo L15B7, couple max 220 Nm ; huile Honda HCF-2. "
                  "Source : gearboxlist « Honda MCKA »"),
    ("Honda", "CVT BRGA"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR",
        remarques="CVT Honda BRGA (2016-2023), CR-V 5 (RW) 1.5 VTEC Turbo L15BE, couple max 240 Nm ; huile Honda "
                  "HCF-2. Source : gearboxlist « Honda BRGA »"),
    ("ZF", "S6-37 (GS6-37)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle ZF S6-37, 6 rapports, moteur longitudinal, couple d'entrée max 370 Nm ; codes BMW "
                  "GS6-37BZ (essence) / GS6-37DZ (diesel) / GS6X37 (xDrive) : E46, E60/E61, E63, E8x, E9x, E84, Z4 "
                  "E85/E86 ; huile BMW MTF LT-2 / LT-3. Source : Wikipedia « ZF S6-37 / S6-53 transmission », Leebmann24"),
    ("ZF", "S6-53 (GS6-53)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle ZF S6-53, 6 rapports, moteur longitudinal, couple d'entrée max 600 Nm ; codes BMW "
                  "GS6-53BZ / GS6-53DZ / GS6X53DZ : 135i, 335i N54, 123d, 325d / 330d, M3, Z4 sDrive35i, 525xd / 530xd ; "
                  "huile BMW MTF LT-2 / LT-3. Source : Wikipedia « ZF S6-53 transmission », Leebmann24"),
    ("PSA", "MB6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle PSA MB6, 6 rapports, moteur transversal, couple max 250 Nm (fiche PSA Powertrain) ; "
                  "associée aux 1.2 PureTech EB2ADT (notices Peugeot / Citroën) ; nouvelle boîte 6 rapports présentée "
                  "en 2017. Source : fiche PSA Powertrain « MB6 », notice Peugeot 208, Automotive Powertrain Technology"),
    ("Renault", "JR5"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80", quantite_huile_l=2.5,
        remarques="Boîte manuelle Renault JR5, 5 rapports (depuis 2001), couple max 200 Nm, moteurs jusqu'à 2,0 L ; "
                  "huile Elf Tranself NFJ 75W-80, 2,5 L. Source : gearboxlist « Renault JR5 »"),
    ("Renault", "TL4"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=1.9,
        remarques="Boîte manuelle Renault TL4, 6 rapports, couple max 240 Nm (260 Nm selon version), moteurs jusqu'à "
                  "2,0 L ; huile Elf Tranself NFJ 75W-80, 1,9 L. Source : gearboxlist « Renault TL4 », avtotachki"),
    ("Renault", "ND4"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.0,
        remarques="Boîte manuelle Renault ND4, 6 rapports (depuis 2008), couple max 320 Nm, moteurs jusqu'à 1,9 L ; "
                  "huile Elf Tranself NFJ 75W-80, 2,0 L. Source : gearboxlist « Renault ND4 »"),
    ("Mercedes-Benz", "716.6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Mercedes-Benz 716.6 (NSG 370), 6 rapports (1999-2016) : versions de base SG-S250 / "
                  "S270 jusqu'à 270 Nm, versions renforcées SG-S370 / S400 / S440 jusqu'à 440 Nm ; huile MB 235.10, "
                  "1,5 à 1,7 L. Source : gearboxlist « Mercedes 716.6 »"),
    ("Hyundai", "M6CF1"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.8,
        remarques="Boîte manuelle Hyundai-Kia M6CF1, 6 rapports, couple max 170 Nm (172 Nm selon l'introduction de la page), moteurs jusqu'à 1,6 L ; huile "
                  "API GL-4 SAE 70W, 1,8 L. Source : gearboxlist « M6CF1 »"),
    ("Hyundai", "M6CF3 / M6CF4"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.9,
        remarques="Boîte manuelle Hyundai-Kia M6CF3 (moteurs jusqu'à 2,0 L) / M6CF4 (jusqu'à 2,4 L), 6 rapports, "
                  "couple max 275 Nm (depuis 2010) ; huile API GL-4 SAE 75W-85, 1,9 à 2,0 L. Source : gearboxlist "
                  "« M6CF3 » et « M6CF4 »"),
    ("Hyundai", "M6GF2"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.9,
        remarques="Boîte manuelle Hyundai-Kia M6GF2, 6 rapports, couple max 400 Nm, moteurs jusqu'à 3,5 L ; huile "
                  "API GL-4 SAE 70W, 1,9 L. Source : gearboxlist « M6GF2 »"),
    ("FPT", "C514"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="CONSTRUCTEUR", quantite_huile_l=1.65,
        remarques="Boîte manuelle Fiat / FPT C514, 5 ou 6 rapports (C514.5 / C514.6), couple max 140 Nm, moteurs "
                  "jusqu'à 1,6 L ; huile SAE 75W-85, 1,65 L. Source : gearboxlist « Fiat C514 »"),
    ("FPT", "C510"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80", quantite_huile_l=1.95,
        remarques="Boîte manuelle Fiat / FPT C510, 5 rapports, couple max 206 Nm, moteurs jusqu'à 2,0 L ; huile SAE "
                  "75W-80, 1,95 L. Source : gearboxlist « Fiat C510 »"),
    ("FPT", "C635"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W", quantite_huile_l=2.8,
        remarques="Boîte manuelle Fiat / FPT C635, 6 rapports, couple max 350 Nm, moteurs jusqu'à 2,4 L ; huile Tutela "
                  "Gearforce 75W, 2,8 L. Source : gearboxlist « Fiat C635 »"),
    ("Opel", "M32 (C544)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=2.4,
        remarques="Boîte manuelle GM M32, appelée C544 chez Fiat / Alfa Romeo / Lancia, 6 rapports, couple max 320 Nm ; "
                  "huile API GL-4 SAE 75W-85, 2,4 L. Source : gearboxlist « Opel M32 » (applications C544)"),
    ("Ford", "M66"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=2.1,
        remarques="Boîte manuelle Ford / Getrag M66, 6 rapports, couple max 450 Nm, moteurs jusqu'à 2,5 L ; huile Ford "
                  "WSS-M2C200-C3, 2,1 L ; Focus ST / RS (C307), Mondeo, Kuga, S-Max, Galaxy, Volvo P1 / P2 / P3, "
                  "Land Rover Freelander 2, Evoque, Discovery Sport. Source : gearboxlist « Ford M66 »"),
    ("Getrag", "GS6-55BG"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Getrag GS6-55BG, 6 rapports : MINI One / Cooper essence R55-R61 (2007-2015). "
                  "Source : MotoringFile (historique des boîtes MINI), MiniMania"),
    ("Getrag", "GS6-53BG"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Getrag GS6-53BG, 6 rapports : MINI Cooper S / John Cooper Works / Cooper SD R55-R61 "
                  "(2007-2015). Source : MotoringFile, MiniMania"),
    ("Getrag", "GS6-53DG"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Getrag GS6-53DG, 6 rapports : MINI One D / Cooper D (N47) R55 / R56 restylées. "
                  "Source : MotoringFile"),
    ("Getrag", "GS6-59SG"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Getrag GS6-59SG, 6 rapports : MINI One / Cooper F55 / F56 / F57 (2015-2024). "
                  "Source : MotoringFile"),
    ("Getrag", "GS6-59BG"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Getrag GS6-59BG, 6 rapports : MINI Cooper S / John Cooper Works F55 / F56 / F57 "
                  "(2015-2024). Source : MotoringFile"),
    ("Aisin", "BG6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Aisin BG6, 6 rapports : MINI John Cooper Works F54 / F60 (2017-2019). "
                  "Source : MotoringFile"),
    ("ZF", "VT1F (CVT)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT", quantite_huile_l=7.6,
        remarques="CVT ZF VT1F (Ecotronic, aussi GACVT16Z / CFT25 / CFT27), à poulies et courroie, 6 rapports simulés en "
                  "mode Steptronic : MINI One / Cooper R50 (2002-2006) et cabriolet R52 One / Cooper (2005-2008), pas les "
                  "Cooper S ; couple max 150 Nm ; huile Esso EZL 799, 7,6 L (vidange 4,3 L). Démarrage par embrayages "
                  "multidisques internes (marche avant / arrière) et non par convertisseur de couple. Source : MiniMania, "
                  "MotoringFile, go4trans « VT1-27 »"),
    ("GM", "6T40"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=8.2,
        remarques="Boîte automatique GM 6T40, 6 rapports, moteur transversal (depuis 2007), couple max 240 Nm ; Dexron VI, "
                  "8,2 L. Source : gearboxlist « GM 6T40 »"),
    ("GM", "6T45"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=8.2,
        remarques="Boîte automatique GM 6T45, 6 rapports, moteur transversal (2008-2019), couple max 315 Nm ; Dexron VI, "
                  "8,2 L. Source : gearboxlist « GM 6T45 »"),
    ("GM", "6L80"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=11.9,
        remarques="Boîte automatique GM 6L80, 6 rapports, moteur longitudinal (2005-2021), couple max 595 Nm ; "
                  "Dexron VI, 11,9 L. Source : gearboxlist « GM 6L80 »"),
    ("Ford", "6R80"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_MERCON_LV", quantite_huile_l=12.4,
        remarques="Boîte automatique Ford 6R80 (dérivée de la ZF 6HP26), 6 rapports, moteur longitudinal, construite "
                  "au Michigan depuis 2008, couple max 800 Nm ; Mercon LV, 12,4 L. Source : gearboxlist « Ford 6R80 »"),
    ("Ford", "10R80"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=10, qualite_huile="FORD_MERCON_ULV", quantite_huile_l=12.4,
        remarques="Boîte automatique Ford / GM 10R80, 10 rapports, moteur longitudinal (depuis 2017), couple max "
                  "800 Nm ; Mercon ULV, 12,4 L. Source : gearboxlist « Ford 10R80 »"),
    ("Ford", "6F35"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_MERCON_LV", quantite_huile_l=8.5,
        remarques="Boîte automatique Ford / GM 6F35, 6 rapports, moteur transversal (depuis 2007, revue en 2012), "
                  "couple max 380 Nm ; Mercon LV, 8,5 L. Source : gearboxlist « Ford 6F35 »"),
    ("Hyundai", "A4CF1"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="CONSTRUCTEUR", quantite_huile_l=6.8,
        remarques="Boîte automatique Hyundai-Kia A4CF1, 4 rapports (2005-2019), couple max 156 Nm, moteurs jusqu'à "
                  "1,6 L ; huile Hyundai ATF SP-III, 6,8 L. Source : gearboxlist « A4CF1 »"),
    ("Hyundai", "A6GF1"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.3,
        remarques="Boîte automatique Hyundai-Kia A6GF1, 6 rapports, couple max 216 Nm, moteurs jusqu'à 2,0 L ; huile "
                  "Hyundai ATF SP-IV, 7,3 L. Source : gearboxlist « A6GF1 »"),
    ("Hyundai", "A6MF1"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.1,
        remarques="Boîte automatique Hyundai-Kia A6MF1, 6 rapports, couple max 235 Nm, moteurs jusqu'à 2,4 L ; huile "
                  "Hyundai ATF SP-IV, 7,1 L. Source : gearboxlist « A6MF1 »"),
    ("Hyundai", "A6MF2"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.1,
        remarques="Boîte automatique Hyundai-Kia A6MF2, 6 rapports, couple max 265 Nm, moteurs jusqu'à 2,4 L (essence "
                  "et petits diesels) ; huile Hyundai ATF SP-IV, 7,1 L. Source : gearboxlist « A6MF2 »"),
    ("Hyundai", "A6LF1"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.8,
        remarques="Boîte automatique Hyundai-Kia A6LF1, 6 rapports, couple max 310 Nm, V6 Lambda 3.0 / 3.3 ; huile "
                  "Hyundai ATF SP-IV, 7,8 L. Source : gearboxlist « A6LF1 »"),
    ("Hyundai", "A6LF2"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.8,
        remarques="Boîte automatique Hyundai-Kia A6LF2, 6 rapports (2009-2020), couple max 400 Nm (350 Nm pour la "
                  "première A6LF2-1), moteurs jusqu'à 3,8 L ; huile Hyundai ATF SP-IV, 7,8 L. Source : gearboxlist "
                  "« A6LF2 »"),
    ("Mercedes-Benz", "5G-Tronic (722.6)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=5, qualite_huile="ATF_MBV236",
        remarques="Boîte automatique Mercedes-Benz 722.6 (5G-Tronic / NAG1), 5 rapports (1995-2014) : « Small NAG » "
                  "jusqu'à 350 Nm (7,0 à 8,0 L), « Large NAG » jusqu'à 600 Nm (7,8 à 9,2 L), versions AMG jusqu'à "
                  "1000 Nm ; huile ATF MB 236.14. Aussi chez Chrysler / Dodge / Jeep (W5A580) et Porsche 996 / 997 "
                  "(A96.10 / A97.01). Source : gearboxlist « Mercedes 722.6 »"),
    ("Audi", "S tronic DL501 (0B5)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="VAG_S_TRONIC",
        remarques="Boîte à double embrayage humide Audi DL501 (0B5), 7 rapports, moteur longitudinal (depuis 2008), "
                  "couple max 550 Nm (600 Nm pour la version renforcée de 2010, V6 TDI) ; huiles G 052 529 A2 + "
                  "G 055 532 A2 (7,5 L + 4,5 L). Source : gearboxlist « DL501 »"),
    ("Audi", "Multitronic 01J"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="VAG_MULTITRONIC", quantite_huile_l=7.5,
        remarques="Transmission à variation continue Audi Multitronic 01J (1999-2013), couple max 310 Nm (330 Nm "
                  "depuis 2004) ; huile G 052 180 A2, 7,5 L. Source : gearboxlist « 01J »"),
    ("ZF", "7DT45 (PDK)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="PORSCHE_PDK",
        remarques="Boîte à double embrayage humide ZF 7DT45 (Porsche PDK), 7 rapports, couple 500 Nm : 911 997.2 / "
                  "991.1 Carrera, Boxster / Cayman 987.2, 981, 982 ; huiles Pentosin FFL-3 (embrayages) et Mobilube "
                  "PTX 75W-90 (pignons). Source : gearboxlist « ZF 7DT45 », just-auto (programme ZF 7DT), BRR Performance"),
    ("ZF", "7DT70 (PDK)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="PORSCHE_PDK",
        remarques="Boîte à double embrayage humide ZF 7DT70 (Porsche PDK renforcée), 7 rapports, couple 780 Nm : "
                  "911 Turbo / GT2 997 et 991. Source : gearboxlist « ZF 7DT-70 », just-auto, BRR Performance"),
    ("ZF", "7DT75 (PDK)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="PORSCHE_PDK",
        remarques="Boîte à double embrayage humide ZF 7DT75 (Porsche PDK), 7 rapports, couple 500 / 780 Nm selon "
                  "version : Panamera 970 (2009-2016). Source : just-auto (programme ZF 7DT), avtotachki"),
    ("ZF", "8DT (PDK)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=8, qualite_huile="PORSCHE_PDK",
        remarques="Boîte à double embrayage ZF 8DT (Porsche PDK 8 rapports), produite à Brandebourg, introduite sur "
                  "la Panamera 971 (2016). Source : CarAdvice (ZF / Porsche 8DT), bulletin Porsche Panamera 971 (NHTSA)"),
    ("Volkswagen", "DSG DQ400E"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=6, qualite_huile="VAG_DSG_DQ250", quantite_huile_l=7.3,
        remarques="Boîte à double embrayage hybride VW DQ400E, 6 rapports (depuis 2014), couple max 400 Nm, moteurs "
                  "jusqu'à 1,4 L (GTE / eHybrid / e-tron / iV) ; huile G 052 182 A2, 7,3 L. Source : gearboxlist « DQ400E »"),
    ("Volkswagen", "01M"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="VAG_TIPTRONIC",
        remarques="Boîte automatique VW 01M, 4 rapports (depuis 1995), couple max 200 Nm, moteurs jusqu'à 2,0 L ; "
                  "ATF G 052 162 A2 (5,6 L) + 75W-90 GL4 pour le pont (1,0 L). Source : gearboxlist « 01M »"),
    ("Volkswagen", "MQ100"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="75W80", quantite_huile_l=1.2,
        remarques="Boîte manuelle VW MQ100, 5 rapports (depuis 2011), couple max 100 Nm, moteurs 1,0 L ; huile "
                  "G 055 512 A2, 1,2 L : up! / Mii / Citigo, Fabia III, Polo V et Ibiza IV 1.0. Source : gearboxlist "
                  "« MQ100 »"),
    ("Renault", "AD4"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="CONSTRUCTEUR", quantite_huile_l=5.7,
        remarques="Boîte automatique Renault AD4, 4 rapports (1991-2002), couple max 190 Nm, moteurs jusqu'à 2,0 L ; "
                  "huile Elf Renaultmatic D2, 5,7 L + 1,0 L (pont). Source : gearboxlist « Renault AD4 »"),
    ("Toyota", "CVT K410"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=6.3,
        remarques="CVT Toyota K410, couple max 120 Nm, moteurs jusqu'à 1,3 L (1KR-FE, 2SZ-FE) : Vitz / Yaris XP90 et "
                  "XP130 ; Toyota CVT Fluid FE (TC avant 2010), 6,3 L. Source : gearboxlist « Toyota K410 »"),
    ("Toyota", "CVT K411"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=6.5,
        remarques="CVT Toyota K411, couple max 140 Nm, 1.3 1NR-FE : Yaris XP130 (2011-2017), Verso-S (2010-2015) ; "
                  "Toyota CVT Fluid FE, 6,5 L. Source : gearboxlist « Toyota K411 »"),
    ("Toyota", "CVT K310"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR", quantite_huile_l=8.1,
        remarques="CVT Toyota K310, couple max 145 Nm, moteurs jusqu'à 1,5 L (1NR-FE, 1NZ-FE) : Ist / Urban Cruiser "
                  "XP110 ; Toyota CVT Fluid TC / FE, 8,1 L. Source : gearboxlist « Toyota K310 »"),
    ("Aisin", "U341E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="ATF_WS", quantite_huile_l=6.4,
        remarques="Boîte automatique Aisin U341E, 4 rapports, couple max 175 Nm, moteurs jusqu'à 1,8 L (1ZZ-FE, "
                  "2ZR-FE) ; Toyota ATF T-IV puis ATF WS depuis 2006, 6,4 L. Source : gearboxlist « Aisin U341E »"),
    ("Renault", "PK4"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.4,
        remarques="Boîte manuelle Renault PK4, 6 rapports, couple max 400 Nm, moteurs jusqu'à 2,0 L ; huile Elf "
                  "Tranself NFP 75W-80, 2,4 L. Source : gearboxlist « Renault PK4 »"),
    ("Renault", "PK6"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.45,
        remarques="Boîte manuelle Renault PK6, 6 rapports, couple max 320 Nm, moteurs jusqu'à 3,0 L ; huile Elf "
                  "Tranself NFP 75W-80, 2,45 L. Source : gearboxlist « Renault PK6 »"),
    ("Renault", "ND8"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="75W80", quantite_huile_l=2.0,
        remarques="Boîte manuelle Renault ND8 (Nissan RS6F52A), 6 rapports (depuis 2007), couple max 380 Nm, moteurs "
                  "jusqu'à 2,5 L, versions à transmission intégrale ; Elf Tranself NFJ 75W-80, 2,0 L. Source : "
                  "gearboxlist « Renault ND8 »"),
    ("Mercedes-Benz", "8G-DCT (724.1)"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_DCT",
        remarques="Boîte à double embrayage humide Mercedes-Benz 8G-DCT (724.1), 8 rapports (depuis 2019), plateforme "
                  "MFA2 : Classe A W177, Classe B W247, CLA C118, GLA H247, GLB X247 ; existe en version hybride "
                  "(8FDCT hybrid). Source : gearboxlist « 8G-DCT 724.1 », bulletin Mercedes-Benz (NHTSA)"),
    ("Chrysler", "TorqueFlite 8 (850RE)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_ZF_LIFEGUARD",
        remarques="TorqueFlite 8 rapports 850RE (ZF 8HP50 assemblée par FCA / Stellantis) : Jeep Wrangler JL et "
                  "Gladiator JT 3.6 / 2.0 (depuis 2020), Ram 1500 DT 3.6 V6 ; huile ZF Lifeguard 8 / Mopar 8 & 9 Speed ATF. "
                  "Source : Quadratec (guide des boîtes Jeep), Pickup Truck Talk, reman-transmission, bulletins "
                  "Stellantis (NHTSA)"),
    ("Aisin", "TF-81SC (6 rapports)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_WS", quantite_huile_l=7.0,
        remarques="Boîte automatique Aisin TF-81SC (AF21 / AWF21 chez Ford, AW6A-EL chez Mazda), 6 rapports, moteur "
                  "transversal (2005-2024), couple max 450 Nm ; Toyota ATF WS, 7,0 L. Source : gearboxlist « TF-81SC »"),
    ("Mazda", "FW6A-EL (Skyactiv-Drive)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=8.0,
        remarques="Boîte automatique Mazda Skyactiv-Drive FW6A-EL, 6 rapports, couple max 350 Nm, moteurs jusqu'à "
                  "2,5 L ; huile Mazda ATF-FZ, 8,0 L. Source : gearboxlist « Mazda FW6A-EL »"),
    ("Mazda", "GW6A-EL (Skyactiv-Drive)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=8.0,
        remarques="Boîte automatique Mazda Skyactiv-Drive GW6A-EL, 6 rapports, couple max 450 Nm (diesels 2.2, "
                  "2.5 Turbo) ; huile Mazda ATF-FZ, 8,0 L. Source : gearboxlist « Mazda GW6A-EL »"),
    ("Mazda", "EW6A-EL (Skyactiv-Drive)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR", quantite_huile_l=7.8,
        remarques="Boîte automatique Mazda Skyactiv-Drive EW6A-EL (depuis 2015), 6 rapports, couple max 300 Nm, "
                  "diesels 1.5 / 1.8 et Skyactiv-X ; huile Mazda ATF-FZ, 7,8 L. Source : gearboxlist « Mazda EW6A-EL »"),
    ("Mazda", "SJ6A-EL"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_WS", quantite_huile_l=7.4,
        remarques="Boîte automatique Mazda SJ6A-EL (Aisin), 6 rapports, propulsion (depuis 2005), couple max 350 Nm : "
                  "MX-5 NC / ND, RX-8, Fiat 124 Spider ; Toyota ATF WS, 7,4 L. Source : gearboxlist « Mazda SJ6A-EL »"),
    ("Mazda", "F4A-EL"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="CONSTRUCTEUR", quantite_huile_l=5.9,
        remarques="Boîte automatique Mazda F4A-EL (4EAT-F), 4 rapports, couple max 150 Nm, moteurs jusqu'à 2,0 L ; "
                  "huile Dexelia ATF M-III, 5,9 L. Source : gearboxlist « Mazda F4A-EL »"),
    ("Mazda", "MM8AX-EC"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="CONSTRUCTEUR", quantite_huile_l=8.3,
        remarques="Boîte automatique Mazda MM8AX-EC, 8 rapports (embrayage multidisque, sans convertisseur), couple "
                  "max 550 Nm, moteurs jusqu'à 3,3 L : CX-60, CX-70, CX-90 ; huile Mazda ATF-A7, 8,3 L. Source : "
                  "gearboxlist « Mazda MM8AX-EC »"),
    ("Subaru", "Lineartronic TR580"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT", quantite_huile_l=12.0,
        remarques="CVT Subaru Lineartronic TR580 (depuis 2011), couple max 250 Nm, moteurs jusqu'à 2,5 L ; Subaru CVT "
                  "Oil Lineartronic II, 12,0 L. Source : gearboxlist « Subaru TR580 »"),
    ("Subaru", "Lineartronic TR690"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_CVT", quantite_huile_l=12.5,
        remarques="CVT Subaru Lineartronic TR690, couple max 250 Nm (400 Nm pour la version renforcée des moteurs "
                  "turbo), moteurs jusqu'à 2,5 L ; Subaru CVT Oil Lineartronic, 12,5 L. Source : gearboxlist "
                  "« Subaru TR690 »"),
    ("Aisin", "U660E"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_WS", quantite_huile_l=6.5,
        remarques="Boîte automatique Aisin U660E (TM-60LS chez Lexus), 6 rapports, moteur transversal (2006-2018), "
                  "couple max 400 Nm, moteurs jusqu'à 3,5 L ; Toyota ATF WS, 6,5 L. Source : gearboxlist « Aisin U660E »"),
    ("Aisin", "A750E / A750F"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=5, qualite_huile="ATF_WS", quantite_huile_l=10.5,
        remarques="Boîte automatique Aisin A750E (propulsion) / A750F (4x4), 5 rapports, couple max 450 Nm, moteurs "
                  "jusqu'à 4,7 L : 4Runner, FJ Cruiser, Hilux, Tacoma, Tundra, Sequoia ; Toyota ATF WS, 10,5 à 11,1 L. "
                  "Source : gearboxlist « Aisin A750E »"),
    ("Aisin", "AB60E / AB60F"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_WS", quantite_huile_l=10.4,
        remarques="Boîte automatique Aisin AB60E / AB60F, 6 rapports, couple max 700 Nm : Toyota Tundra XK50 et "
                  "Sequoia XK60 ; Toyota ATF WS, 10,4 L. Source : gearboxlist « Aisin AB60E »"),
    ("Aisin", "AC60E / AC60F"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_WS", quantite_huile_l=10.1,
        remarques="Boîte automatique Aisin AC60E / AC60F, 6 rapports, couple max 420 Nm : Hilux AN120, Tacoma N300, "
                  "Fortuner, HiAce H300 ; Toyota ATF WS, 10,1 L. Source : gearboxlist « Aisin AC60E »"),
    ("GM", "6L50"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=6, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=9.7,
        remarques="Boîte automatique GM 6L50, 6 rapports, propulsion, couple max 450 Nm, moteurs jusqu'à 4,6 L ; "
                  "Dexron VI, 9,7 L. Source : gearboxlist « GM 6L50 »"),
    ("Porsche", "G86 (5 rapports)"): dict(
        type_de_boite="MANUELLE", nombre_rapport=5, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G86/00 (1997-1999) puis G86/01 (2000-2004), 5 rapports : Boxster 986 "
                  "(dérivée d'une boîte Audi). Source : Pelican Parts (types de boîtes Boxster / 996 / 997), Stuttcars"),
    ("Porsche", "G86/20"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G86/20, 6 rapports (2000-2004) : Boxster S 986. Source : Pelican Parts, "
                  "Rennlist, Design911"),
    ("Porsche", "G87"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G87 (G87/20…), 6 rapports : Boxster / Cayman 987 (depuis 2005). Source : "
                  "Rennlist, Design911, Eurospares"),
    ("Porsche", "G96"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G96, 6 rapports : 911 996 (Carrera, Carrera 4, Turbo, GT2, GT3). Source : "
                  "Total 911 (histoire des boîtes manuelles 911), Pelican Parts, Design911"),
    ("Porsche", "G97"): dict(
        type_de_boite="MANUELLE", nombre_rapport=6, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G97 (Aisin pour les Carrera), 6 rapports : 911 997 phases 1 et 2 (codes "
                  "G97.05, G97.31, G97.35, G97.50…). Source : Total 911, Stuttcars (codes 997), Pelican Parts"),
    ("Porsche", "G91"): dict(
        type_de_boite="MANUELLE", nombre_rapport=7, qualite_huile="CONSTRUCTEUR",
        remarques="Boîte manuelle Porsche G91 (G91.05, G91.06…), 7 rapports : 911 991. Source : Eurospares "
                  "(catalogue 991 Gen. 2)"),
    ("GM", "9T50"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=9, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=9.0,
        remarques="Boîte automatique GM 9T50, 9 rapports, moteur transversal, couple max 380 Nm, moteurs jusqu'à 2,0 L ; "
                  "Dexron VI, 9,0 L. Source : gearboxlist « GM 9T50 »"),
    ("GM", "9T65"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=9, qualite_huile="ATF_DEXRON_VI", quantite_huile_l=9.5,
        remarques="Boîte automatique GM 9T65, 9 rapports, moteur transversal (depuis 2017), couple max 480 Nm, "
                  "moteurs jusqu'à 3,6 L ; Dexron VI, 9,5 L. Source : gearboxlist « GM 9T65 »"),
    ("GM", "8L45"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="CONSTRUCTEUR", quantite_huile_l=10.8,
        remarques="Boîte automatique GM 8L45, 8 rapports, propulsion (depuis 2015), couple max 420 Nm, moteurs "
                  "jusqu'à 3,6 L ; Dexron HP, 10,8 L. Source : gearboxlist « GM 8L45 »"),
    ("GM", "8L90"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="CONSTRUCTEUR", quantite_huile_l=10.8,
        remarques="Boîte automatique GM 8L90, 8 rapports, propulsion, couple max 860 Nm ; Dexron HP, 10,8 L. "
                  "Source : gearboxlist « GM 8L90 »"),
    ("GM", "10L80"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=10, qualite_huile="CONSTRUCTEUR", quantite_huile_l=12.1,
        remarques="Boîte automatique GM / Ford 10L80, 10 rapports, propulsion, couple max 800 Nm, moteurs jusqu'à "
                  "6,2 L ; Dexron ULV, 12,1 L. Source : gearboxlist « GM 10L80 »"),
    ("Mercedes-Benz", "722.7"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=5, qualite_huile="ATF_MBV236", quantite_huile_l=6.3,
        remarques="Boîte automatique Mercedes-Benz 722.7, 5 rapports (1997-2005), couple max 180 Nm (205 Nm selon "
                  "version), moteurs jusqu'à 1,9 L (2,1 L) : Classe A W168, Vaneo ; ATF MB 236.12, 6,3 L. Source : "
                  "gearboxlist « Mercedes 722.7 »"),
    ("Aisin", "TG-81SD (AWF8G55)"): dict(
        type_de_boite="AUTOMATIQUE", nombre_rapport=8, qualite_huile="ATF_WS", quantite_huile_l=7.0,
        remarques="Boîte automatique Aisin TG-81SD (AWF8G55), 8 rapports (depuis 2015), couple cumulé moteur + "
                  "électrique jusqu'à 650 Nm, moteurs 2,0 L : Volvo SPA les plus puissantes dont les hybrides "
                  "rechargeables T8 (S60 III, S90 II, V60 II, V90 II, XC60 II, XC90 II) ; Toyota ATF WS, 7,0 L. "
                  "Source : gearboxlist « Aisin TG-81SD »"),
    ("Hyundai", "7DCT D7GF1"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_DCT",
        remarques="Double embrayage sec 7 rapports Hyundai Powertech D7GF1, petits moteurs (≈ 220 Nm). "
                  "Source : Gears Magazine, araclo"),
    ("Hyundai", "7DCT D7UF1"): dict(
        type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=7, qualite_huile="ATF_DCT", quantite_huile_l=2.0,
        remarques="Double embrayage sec 7 rapports Hyundai D7UF1 (Dymos), jusqu'à 340 Nm, depuis 2015. "
                  "Source : go4trans, Gears Magazine"),
}


def types_electriques(eng):
    """Vrai si un moteur de la ligne est électrique ou hybride (boîtes spécifiques, non traitées ici)."""
    return any(e.get("type_moteur") in {"ELEC", "HYB_E", "HYB_TE"} for e in eng)


# générations Opel citées par gearboxlist pour chaque boîte manuelle
OPEL_F13 = {"agila a", "astra f", "astra g", "astra h", "corsa a", "corsa b", "corsa c", "corsa d", "combo a",
            "combo b", "combo c", "kadett e", "meriva a", "meriva b", "tigra a", "tigra b", "vectra a", "vectra b"}
OPEL_F17 = {"adam", "agila a", "astra f", "astra g", "astra h", "astra j", "astra k", "corsa b", "corsa c", "corsa d",
            "corsa e", "combo b", "combo c", "combo d", "kadett e", "meriva a", "meriva b", "mokka a", "signum",
            "tigra a", "tigra b", "vectra a", "vectra b", "vectra c", "zafira a", "zafira b", "zafira c"}
OPEL_M32 = {"adam", "astra h", "astra j", "astra k", "cascada", "combo d", "corsa d", "corsa e", "insignia a",
            "insignia b", "meriva a", "meriva b", "mokka a", "signum", "zafira b", "zafira c", "vectra c"}


def _generations_opel(texte):
    t = texte.casefold()
    gens = {f"{m} {g}" for m, g in re.findall(
        r"\b(agila|astra|corsa|combo|kadett|meriva|tigra|vectra|zafira|insignia|mokka)\s+([a-l])\b", t)}
    gens |= {f"{m} {g}" for m, g in re.findall(
        r"\b(astra|corsa|vectra|zafira|meriva|insignia)\s+mk\s?\d+\s*\(([a-l])\)", t)}   # Vauxhall
    gens |= {m for m in ("adam", "signum", "cascada") if re.search(rf"\b{m}\b", t)}
    if "zafira tourer" in t:
        gens.add("zafira c")
    if "tigra twintop" in t:
        gens.add("tigra b")
    if re.search(r"\bmokka x\b", t):
        gens.add("mokka a")
    return gens


# générations BMW citées par Wikipedia pour les boîtes manuelles ZF S6-37 / S6-53
BMW_ZF_S6 = {"E46", "E60", "E61", "E63", "E64", "E81", "E82", "E87", "E88", "E90", "E91", "E92", "E93", "E84",
             "E85", "E86", "E89"}


# Renault / Dacia : (modèle, génération CarsCosts) des listes gearboxlist (codes usine X85 = « R », X84 = « M »,
# X95 = « Z », XFB = « B9A », J84 = « JM », J95 = « JZ », X74 = « G », X91 = « T », C44 = « CN0 », J77 = « JP0 »,
# K67 = « F67 », HS = « HSA »)
RENAULT_JR5 = {("duster", "hsa"), ("dokker", "f67"), ("logan", "l90"), ("logan", "l52"), ("sandero", "b90"),
               ("sandero", "b52"), ("lodgy", "j92"), ("captur", "j87"), ("clio", "b/c/s"), ("clio", "r"),
               ("clio", "x98"), ("clio", "bf"), ("fluence", "l38"), ("kangoo", "kc"), ("kangoo", "kw"),
               ("laguna", "g"), ("mégane", "m"), ("mégane", "z"), ("modus", "jp0"), ("scénic", "jm"),
               ("twingo", "cn0")}
# AD4 (gearboxlist) : codes usine X53 = « B53 », X57 = « 57 », J66 = « JE0 », X56 = « B56 », X64 = « BA »,
# J64 = « JA »
RENAULT_AD4 = {("19", "b53"): (1991, 1997), ("clio", "57"): (1991, 1998), ("espace", "je0"): (1996, 2000),
               ("laguna", "b56"): (1993, 1998), ("mégane", "ba"): (1995, 2000), ("mégane scénic", "ja"): (1996, 1999)}
# DP0 (AL4) : modèles Renault à moteur transversal de la période 1998-2011 (Twingo : boîte robotisée Quickshift)
RENAULT_DP0 = {("clio", "b/c/s"), ("clio", "r"), ("kangoo", "kc"), ("kangoo", "kw"), ("mégane", "ba"),
               ("mégane scénic", "ja"), ("mégane", "m"), ("mégane", "z"), ("scénic", "jm"), ("scénic", "jz"),
               ("modus", "jp0"), ("laguna", "b56"), ("laguna", "g")}
# TL4 : année de début d'application
RENAULT_TL4 = {("captur", "j87"): 2013, ("captur", "hjb"): 2019, ("clio", "r"): 2006, ("clio", "x98"): 2016,
               ("clio", "bf"): 2019, ("fluence", "l38"): 2009, ("kadjar", "ha"): 2015, ("kangoo", "kw"): 2007,
               ("kangoo", "kfb"): 2021, ("laguna", "t"): 2007, ("latitude", "l70"): 2010, ("lodgy", "j92"): 2012,
               ("mégane", "m"): 2005, ("mégane", "z"): 2008, ("mégane", "b9a"): 2016, ("modus", "jp0"): 2005,
               ("scénic", "jm"): 2006, ("scénic", "jz"): 2009, ("scénic", "jfa"): 2016, ("talisman", "l2m"): 2015,
               ("dokker", "f67"): 2018, ("jogger", "rji"): 2021}
RENAULT_ND4 = {("fluence", "l38"): (2012, 2015), ("kadjar", "ha"): (2015, 2018), ("mégane", "z"): (2008, 2016),
               ("mégane", "b9a"): (2016, 2018), ("scénic", "jz"): (2009, 2016), ("scénic", "jfa"): (2016, 2018),
               ("espace", "rfc"): (2015, 2018), ("talisman", "l2m"): (2015, 2018)}
# 722.6 : génération → (première, dernière année), liste gearboxlist
NAG1 = {"W202": (1996, 2001), "W203": (2000, 2007), "CL203": (2000, 2007), "W204": (2007, 2011), "C140": (1995, 1998),
        "C215": (1999, 2006), "C216": (2006, 2013), "C208": (1997, 2003), "C209": (2002, 2009), "C219": (2004, 2006),
        "W210": (1996, 2002), "W211": (2002, 2009), "W212": (2009, 2013), "W463": (1996, 2012), "W163": (1997, 2005),
        "W140": (1996, 1998), "W220": (1998, 2005), "W221": (2006, 2013), "C199": (2003, 2010), "R129": (1995, 2001),
        "R230": (2001, 2011), "R170": (1996, 2004), "R171": (2004, 2011), "W639": (2003, 2014), "W240": (2002, 2013),
        "V240": (2002, 2013), "LX": (2004, 2010), "LD": (2010, 2014), "LC": (2008, 2014), "WD": (2010, 2013),
        "LE": (2004, 2008), "KA": (2006, 2011), "XK": (2005, 2010), "KK": (2007, 2012), "WK": (2004, 2010),
        "WK2": (2010, 2013), "JK": (2011, 2018), "ZH": (2003, 2007), "996": (2000, 2006), "997": (2006, 2010)}
# PK4 / PK6 (gearboxlist) : J81 = « JK », JFC = « RFC », X74 = « G », X91 = « T », X84 = « M », X95 = « Z »,
# XFB = « B9A », J84 = « JM », J95 = « JZ », B73 = « BJ0 », J66 = « JE0 », D66 = « DE0 »
RENAULT_PK4 = {("espace", "jk"): (2006, 2014), ("espace", "rfc"): (2015, 2018), ("laguna", "g"): (2005, 2007),
               ("laguna", "t"): (2007, 2015), ("latitude", "l70"): (2010, 2015), ("mégane", "m"): (2005, 2008),
               ("mégane", "z"): (2009, 2016), ("mégane", "b9a"): (2017, 2021), ("scénic", "jm"): (2006, 2009),
               ("scénic", "jz"): (2009, 2016), ("scénic", "jfa"): (2018, 2020), ("talisman", "l2m"): (2018, 2020),
               ("vel satis", "bj0"): (2005, 2009)}
RENAULT_PK6 = {("avantime", "de0"): (2001, 2003), ("espace", "je0"): (2000, 2002), ("espace", "jk"): (2002, 2013),
               ("laguna", "g"): (2000, 2007), ("trafic", "x83"): (2001, 2011), ("vel satis", "bj0"): (2002, 2009)}
# Mercedes 716.6 seule citée (les W204 / W212 / R171 / W639 ont aussi reçu la 711.6 : non attribués)
MB_716_6 = {"W203", "CL203", "C208", "C209", "W210", "W211", "W163", "R170"}


# Hyundai / Kia : codes de génération cités par gearboxlist pour chaque boîte manuelle 6 rapports
HK_M6CF1 = {"RB", "YC", "BN7", "BC3", "GS", "SU2", "MD", "AD", "GB", "GD", "PD", "VF", "OS", "SX2", "FS", "QX",
            "HC", "JD", "CD", "TD", "YD", "BD", "RP", "KY", "CL4", "QB", "UB", "FB", "YB", "AM", "PS", "SK3", "SP2",
            "YN"}
HK_M6CF3 = {"BN7", "MD", "AD", "GD", "PD", "LM", "VF", "OS", "TL", "YF", "LF", "FS", "JS", "GS", "SU2", "RP", "KY",
            "TD", "YD", "BD", "JD", "TF", "JF", "SL", "QL", "NQ5", "YB", "YN", "SP2", "PS"}
# automatiques Hyundai / Kia (gearboxlist)
HK_A4CF1 = {"MC", "RB", "PB", "GB", "JC", "FD", "HD", "TB", "LD", "ED", "JB", "QB", "UB", "AM", "YN"}
HK_A6GF1 = {"RB", "YC", "BC3", "GS", "SU2", "MD", "AD", "CN7", "GD", "PD", "OS", "HC", "FS", "JS", "QX", "JD", "CD",
            "TD", "YD", "BD", "RP", "QB", "UB", "FB", "YB", "AM", "PS", "SK3", "SP2", "YN"}
HK_A6MF1 = {"GS", "SU2", "MD", "AD", "CN7", "TG", "HG", "IG", "GD", "PD", "LM", "VF", "YF", "LF", "DN8", "TL", "NX4",
            "VG", "YG", "TD", "YD", "BD", "DL3", "TF", "JF", "PS", "SK3", "SL", "QL", "NQ5"}
HK_A6MF2 = {"GS", "SU2", "TG", "HG", "IG", "LM", "VF", "LX3", "CM", "DM", "TM", "YF", "LF", "DN8", "TL", "VG", "YG",
            "RP", "TF", "JF", "XM", "UM", "SL", "QL", "NQ5"}
HK_A6LF1 = {"TG", "HG", "IG", "NC", "CM", "DM", "VG", "YG", "XM", "UM", "GH"}
HK_A6LF2 = {"TG", "HG", "IG", "NC", "CM", "DM", "YF", "LF", "LM", "TL", "VG", "YG", "VQ", "YP", "TF", "JF", "XM", "UM",
            "SL", "QL", "GH"}
HK_M6GF2 = {"PD", "LM", "CM", "DM", "YF", "LF", "TL", "JS", "RP", "MG", "TF", "JF", "XM", "UM", "SL", "QL"}


# Fiat / Alfa Romeo / Lancia : code de type (génération CarsCosts) → (première, dernière année), listes gearboxlist
FIAT_C514 = {"955": (2008, 2018), "312": (2007, 2026), "330": (2012, 2022), "351": (2012, 2022), "198": (2007, 2014),
             "119": (2000, 2010), "223": (2000, 2010), "263": (2009, 2019), "199": (2005, 2018), "350": (2003, 2012),
             "323": (2007, 2018), "169": (2003, 2012), "319": (2011, 2026), "188": (1999, 2007), "187": (2000, 2010),
             "192": (2001, 2007), "356": (2015, 2020), "843": (2003, 2011), "846": (2011, 2024)}
FIAT_C510 = {"930": (1994, 2000), "937": (2000, 2010), "167": (1992, 1998), "932": (1997, 2005), "916": (1994, 2004),
             "955": (2008, 2018), "312": (2007, 2026), "330": (2012, 2022), "351": (2012, 2022), "334": (2014, 2026),
             "183": (1995, 2005), "182": (1995, 2001), "175": (1993, 2000), "119": (2000, 2010), "223": (2000, 2010),
             "263": (2009, 2019), "225": (2007, 2014), "350": (2003, 2012), "323": (2007, 2018), "185": (1996, 2002),
             "186": (1998, 2010), "169": (2003, 2012), "319": (2011, 2026), "176": (1993, 1999), "188": (1999, 2007),
             "199": (2005, 2018), "192": (2001, 2007), "356": (2015, 2026), "836": (1993, 1999), "839": (1998, 2005),
             "843": (2003, 2011), "846": (2011, 2024)}
FIAT_C635 = {"939": (2010, 2011), "940": (2010, 2020), "955": (2010, 2018), "330": (2013, 2020), "351": (2013, 2020),
             "334": (2014, 2026), "198": (2010, 2014), "263": (2012, 2022), "JC": (2011, 2016), "356": (2015, 2026),
             "844": (2011, 2014)}
FIAT_C544 = {"939": (2005, 2011), "940": (2010, 2020), "955": (2008, 2018), "198": (2007, 2014), "194": (2005, 2010),
             "263": (2010, 2026), "225": (2008, 2016), "199": (2005, 2016), "350": (2004, 2016), "323": (2007, 2018),
             "186": (2006, 2010), "192": (2004, 2008), "844": (2008, 2014)}


# Ford USA : (modèle, génération CarsCosts) → années, listes gearboxlist
FORD_US_6R80 = {("f-150", "p415"): (2008, 2014), ("f-150", "p552"): (2014, 2016), ("expedition", "u324"): (2008, 2017),
                ("mustang", "s197"): (2010, 2014), ("mustang", "s550"): (2015, 2017), ("transit", "v363"): (2014, 2018)}
FORD_US_10R80 = {("f-150", "p552"): (2017, 2020), ("f-150", "p702"): (2020, 2026), ("expedition", "u553"): (2017, 2026),
                 ("explorer", "u625"): (2019, 2024), ("mustang", "s550"): (2018, 2023)}
FORD_US_6F35 = {("escape", "zc / zd"): (2008, 2012), ("escape", "c520"): (2012, 2019), ("fusion", "cd3"): (2009, 2012),
                ("fusion", "cd4"): (2012, 2020), ("explorer", "u502"): (2011, 2019), ("edge", "cd539"): (2014, 2018)}
# GM 6T40 / 6T45 : générations Opel (via _generations_opel) et codes Chevrolet / Holden des listes gearboxlist
GM_6T_AUTRES = {"j300", "j309", "v300", "gamma ii", "t300", "c140", "v250", "jg / jh", "tm", "tj", "em", "ep", "cg"}
GM_6T40 = {"astra j", "zafira c", "mokka a", "antara", "insignia b", "j300", "jg / jh", "j309", "v300", "em",
           "gamma ii", "t300", "tm", "tj", "c140", "cg", "v250", "ep"}
GM_6T45 = {"astra j", "zafira c", "antara", "cascada", "insignia a", "j309", "gamma ii", "tj", "c140", "cg", "v250",
           "ep"}


def essence_seule(eng):
    return bool(eng) and all(e.get("carburant") == "ESS" for e in eng)


# Ford : (modèle, génération CarsCosts) cités par gearboxlist pour chaque boîte manuelle
FORD_IB5 = {("b-max", "jk8"), ("ecosport", "b515"), ("c-max", "c214"), ("c-max", "c344"), ("fiesta", "mk4"),
            ("fiesta", "mk5"), ("fiesta", "mk6"), ("focus", "c170"), ("focus", "c307"), ("focus", "c346"),
            ("fusion", "ju2"), ("ka", "rb"), ("ka+", "b515"), ("mondeo", "cd345"), ("puma", "coupé"),
            ("tourneo courier", "b460")}
FORD_MTX75 = {("c-max", "c214"), ("cougar", "mc"), ("focus", "c170"), ("focus", "c307"), ("focus", "c346"),
              ("galaxy", "cd340"), ("mondeo", "cdw27"), ("mondeo", "cd132"), ("mondeo", "cd345"), ("s-max", "cd340"),
              ("tourneo connect", "v408")}
FORD_IB6 = {("c-max", "c344"), ("ecosport", "b515"), ("fiesta", "mk6"), ("focus", "c346"), ("mondeo", "cd391"),
            ("kuga", "c520"), ("tourneo connect", "v408")}
FORD_B6P = {("fiesta", "mk7"), ("focus", "c519"), ("kuga", "c482"), ("puma", "j2k"), ("tourneo courier", "b460"),
            ("tourneo courier", "b795"), ("tourneo connect", "v408")}
FORD_MMT6 = {("c-max", "c214"), ("c-max", "c344"), ("ecosport", "b515"), ("edge", "cd539"), ("focus", "c307"),
             ("focus", "c346"), ("focus", "c519"), ("galaxy", "cd340"), ("galaxy", "cd539"), ("kuga", "c394"),
             ("kuga", "c520"), ("kuga", "c482"), ("mondeo", "cd132"), ("mondeo", "cd345"), ("mondeo", "cd391"),
             ("s-max", "cd340"), ("s-max", "cd539"), ("tourneo connect", "v408")}


# DQ400E : (modèle, génération CarsCosts) → première année ; 01M : → (première, dernière année) — gearboxlist
VAG_DQ400E = {("a3", "8V"): 2014, ("a3", "8Y"): 2020, ("q3", "F3"): 2021, ("leon", "KL"): 2020, ("tarraco", "KN2"): 2021,
              ("kodiaq", "PS"): 2023, ("octavia", "NX"): 2020, ("superb", "3V"): 2019, ("superb", "3Y"): 2024,
              ("arteon", "3H"): 2020, ("golf", "MK7"): 2014, ("golf", "MK8"): 2020, ("passat", "B8"): 2015,
              ("passat", "B9"): 2024, ("tiguan", "CT1"): 2023, ("formentor", "KM"): 2020}
VAG_01M = {("golf", "MK3"): (1995, 1998), ("golf", "MK4"): (1997, 2006), ("vento", "1H2"): (1995, 1999),
           ("bora", "1J2"): (1996, 2006), ("passat", "B4"): (1995, 1997), ("new beetle", "9C"): (1998, 2005),
           ("leon", "1M"): (1998, 2005), ("toledo", "1L"): (1998, 1999), ("octavia", "1U"): (1996, 2011),
           ("a3", "8L"): (1996, 2003)}
TOYOTA_U341E = {"T250": (2003, 2009), "E150": (2006, 2013), "E180": (2012, 2016), "T230": (1999, 2006),
                "E120": (2000, 2007), "E140": (2008, 2014), "E170": (2013, 2016), "XA20": (2000, 2006)}
# ZF 9HP « 948TE » chez FCA (gearboxlist « ZF 9HP48 »)
FCA_9HP = {("cherokee", "KL"): (2013, 2023), ("compass", "MP"): (2016, 2026), ("renegade", "BU"): (2014, 2026),
           ("commander", "K8"): (2018, 2026), ("200", "UF"): (2014, 2016), ("pacifica", "RU"): (2016, 2026),
           ("voyager", "RU"): (2016, 2026)}
# Aisin TF-80SC « AM6 » chez PSA (codes CarsCosts ; liste gearboxlist)
PSA_AM6 = {("307", "T5"): (2005, 2009), ("307", "T6"): (2005, 2009), ("308", "T7"): (2007, 2013),
           ("407", "6D"): (2005, 2011), ("508", "W2"): (2010, 2014), ("607", "9D"): (2004, 2010),
           ("expert", "G9"): (2010, 2016), ("3008", "T84"): (2008, 2013), ("5008", "T87"): (2009, 2013),
           ("c4", "L"): (2004, 2010), ("c4 picasso", "U"): (2006, 2013), ("c5", "DC"): (2004, 2008),
           ("c5", "RD"): (2007, 2013), ("c6", "C6"): (2005, 2012), ("jumpy", "G9"): (2010, 2016),
           ("ds4", "B75"): (2010, 2013), ("ds5", "B81"): (2011, 2013)}
# Opel « AF40-6 » (= TF-80SC) : générations citées par gearboxlist
OPEL_AF40 = {"astra h", "astra j", "cascada", "insignia a", "signum", "vectra c", "zafira b", "zafira c", "meriva b"}
AISIN_TF81 = {("galaxy", "CD340"): (2006, 2015), ("s-max", "CD340"): (2006, 2014), ("mondeo", "CD345"): (2007, 2014),
              ("freelander", "L359"): (2006, 2014), ("mazda6", "GG"): (2005, 2008), ("mazda6", "GH"): (2007, 2012),
              ("mpv", "LV / LW / LY"): (2006, 2016)}
TOYOTA_U660E = {"XV40": (2006, 2012), "XV50": (2011, 2017), "XV60": (2012, 2018), "XX30": (2007, 2012),
                "XX40": (2012, 2018), "T270": (2008, 2015), "XU50": (2013, 2016), "XA30": (2009, 2012),
                "XA40": (2012, 2018), "XL30": (2010, 2016), "AV10": (2008, 2016), "GV10": (2008, 2016),
                "R20": (2009, 2015), "AL10": (2008, 2015)}
TOYOTA_A750 = {"N210": (2002, 2009), "N280": (2009, 2024), "FJ CRUISER": (2006, 2022), "AN10": (2004, 2015),
               "SEQUOIA I": (2004, 2007), "TACOMA II": (2004, 2015), "TUNDRA I": (2004, 2006), "TUNDRA II": (2006, 2014),
               "SEQUOIA II": (2007, 2009)}
AUDI_01J = {"B6": (2000, 2004), "B7": (2004, 2008), "C5": (1999, 2005), "C6": (2005, 2011), "D3": (2003, 2010)}
FORD_M66 = {("focus", "c307"), ("galaxy", "cd340"), ("kuga", "c394"), ("mondeo", "cd345"), ("s-max", "cd340")}
# Volvo sur plateformes Ford (génération CarsCosts → années), listes gearboxlist IB5 / MTX75 / M66
VOLVO_FORD = {"P1-C1": (2004, 2013), "P3": (2006, 2018), "P1-V40": (2012, 2018), "P2": (2002, 2010)}


def nb_cyl_tot(eng):
    return max((e.get("nombre_cylindres") or 0 for e in eng), default=0)


# modèles VAG à moteur transversal équipés des boîtes MQ200 / MQ250 / MQ350 (listes gearboxlist), avec année minimale
# et, quand la génération suivante n'y figure plus, année de lancement maximale
VAG_MQ = [(re.compile(p, re.I), a, b) for p, a, b in (
    (r"\bgolf\b(?!.*\bMk8\b)", 1997, 2019), (r"\b(jetta|bora)\b", 1998, 2024), (r"\bpolo\b", 2001, 2016),
    (r"\blupo\b", 1998, 2005), (r"\bfox\b", 2005, 2011),
    (r"beetle|coccinelle", 1997, 2019), (r"\bcaddy\b", 2003, 2026), (r"\beos\b", 2006, 2015),
    (r"\bpassat\b", 2005, 2022), (r"\bCC\b", 2008, 2016), (r"scirocco", 2008, 2017), (r"tiguan", 2007, 2023),
    (r"touran", 2003, 2026), (r"sharan", 2010, 2022), (r"arteon", 2017, 2020), (r"taigo", 2021, 2026),
    (r"\b(A1|S1|A2|A3|S3|Q2|Q3)\b", 1996, 2026), (r"\bTT\b", 1998, 2023),
    (r"altea", 2004, 2015), (r"cordoba", 2002, 2008), (r"\bleon\b", 1999, 2019), (r"ibiza", 2008, 2016),
    (r"toledo", 1999, 2009), (r"fabia", 1999, 2020), (r"karoq", 2017, 2026), (r"kodiaq", 2016, 2023),
    (r"octavia", 1996, 2026), (r"roomster", 2006, 2015), (r"\brapid\b", 2012, 2026), (r"\byeti\b", 2009, 2017),
    (r"superb", 2008, 2026))]


def _vag_mq(texte, annee):
    return any(rx.search(texte) and a <= annee <= b for rx, a, b in VAG_MQ)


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
        gen_a = (d.get("generation") or "").upper().strip()
        mod_a = (d.get("modele") or "").casefold()
        if nom == "DSG 6 rapports (DQ400E)" and couple and couple <= 400 \
                and (mod_a, gen_a) in VAG_DQ400E and VAG_DQ400E[(mod_a, gen_a)] <= annee:
            return ("Volkswagen", "DSG DQ400E")
        if nom == "BVA 4 rapports" and couple and couple <= 200 and eng \
                and max((e.get("cylindree_l") or 0 for e in eng), default=0) <= 2.0 \
                and (mod_a, gen_a) in VAG_01M and VAG_01M[(mod_a, gen_a)][0] <= annee <= VAG_01M[(mod_a, gen_a)][1]:
            return ("Volkswagen", "01M")
        if nom.startswith(("BVA", "Tiptronic")) and couple and couple <= 370 and 1996 <= annee <= 2008 \
                and (mod_a, gen_a) in {("passat", "B5"), ("superb", "3U"), ("phaeton", "3D")}:
            return ("ZF", "5HP")          # « 01V » (ZF 5HP19), gearboxlist « ZF 5HP19 »
        if nom == "BVM 5 rapports" and couple and couple <= 100 and eng \
                and max((e.get("cylindree_l") or 0 for e in eng), default=0) <= 1.05 \
                and (re.search(r"\bup!|\bmii\b|citigo", mod_a) and annee >= 2011
                     or (mod_a, gen_a) in {("fabia", "NJ"), ("polo", "6R"), ("ibiza", "6J")} and annee >= 2014):
            return ("Volkswagen", "MQ100")
        if nom == "S tronic 7 rapports" and couple:
            if gen_a in {"B8", "8T", "8R", "C7", "8K", "4G"} and 2008 <= annee <= 2018 and couple <= 600:
                return ("Audi", "S tronic DL501 (0B5)")
            if gen_a in {"8X", "GB", "8P", "8V", "8Y", "GA", "8U", "8J", "8S"}:
                if couple <= 250 and annee >= 2008:
                    return ("Volkswagen", "DSG DQ200")
                if couple <= 350 and annee < 2017:
                    return ("Volkswagen", "DSG DQ250")
                if couple <= 420 and annee >= 2017:
                    return ("Volkswagen", "DSG DQ381")
            return None
        if nom == "CVT Multitronic" and couple and gen_a in AUDI_01J \
                and AUDI_01J[gen_a][0] <= annee <= AUDI_01J[gen_a][1] and couple <= (330 if annee >= 2004 else 310):
            return ("Audi", "Multitronic 01J")
        if nom == "DSG 6 rapports (DQ250)":
            return ("Volkswagen", "DSG DQ250")
        if nom == "DSG 7 rapports (DQ381)":
            return ("Volkswagen", "DSG DQ381" if annee >= 2017 else "DSG DQ250")
        m = re.fullmatch(r"Tiptronic (\d) rapports", nom)
        if m:
            n = int(m.group(1))
            if marque == "Volkswagen" and re.search(r"touareg", texte, re.I):
                if re.search(r"\b7L\b", texte) and 2002 <= annee <= 2010:
                    return ("Aisin", "TR-60SN (09D)")
                if re.search(r"\b7P\b", texte) and n == 8 and 2010 <= annee <= 2018 and not types_electriques(eng):
                    return ("Aisin", "TR-80SD (0C8)")
                return None
            if marque.startswith("Audi") and re.search(r"\bQ7\b.*\b4L\b|\b4L\b.*\bQ7\b", texte):
                if n == 6 and 2005 <= annee < 2010:
                    return ("Aisin", "TR-60SN (09D)")
                if n == 8 and 2010 <= annee <= 2015:
                    return ("Aisin", "TR-80SD (0C8)")
                return None
            if marque.startswith("Audi") and RE_AUDI_LONGI.search(texte):
                if n == 8 and annee >= 2010:
                    return ("ZF", "8HP")
                if n == 6 and 2004 <= annee < 2011:
                    return ("ZF", "6HP")
                if n == 5 and 1995 <= annee < 2005:
                    return ("ZF", "5HP")
        if marque == "Volkswagen" and nom.startswith("BVA") and re.search(r"touareg.*\b7L\b", texte, re.I) \
                and 2002 <= annee <= 2010:
            return ("Aisin", "TR-60SN (09D)")
        if nom in ("BVM 5 rapports", "BVM 6 rapports") and couple and eng and not types_electriques(eng) \
                and not RE_AUTO_SEULE.search(texte) and _vag_mq(texte, annee):
            if couple <= 200:
                return ("Volkswagen", "MQ200 (02T / 0AJ)")
            if couple <= 250 and annee >= 2003:
                return ("Volkswagen", "MQ250 (02R / 02S)")
            if nom == "BVM 6 rapports" and couple <= (400 if annee >= 2005 else 320):
                return ("Volkswagen", "MQ350 (02M / 02Q)")
        return None

    # FCA / Stellantis récents : ZF 9HP (948TE) en transversal, TorqueFlite 8 (850RE / 8HP75) en longitudinal
    if marque in {"Jeep", "Chrysler", "Dodge", "Ram"} and nom.startswith("BVA") and couple and eng:
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").upper().strip())
        if mg in FCA_9HP and FCA_9HP[mg][0] <= annee <= FCA_9HP[mg][1] and couple <= 480 \
                and not types_electriques(eng):
            return ("ZF", "9HP")
        if mg[1] in {"JL", "JT", "DT", "WL"} and annee >= 2018:
            if types_electriques(eng) and mg[1] == "JL":
                return ("ZF", "8HP")            # Wrangler 4xe : 8P75PH
            if not types_electriques(eng):
                essence_v6 = nb_cyl_tot(eng) == 6 and all(e.get("carburant") == "ESS" for e in eng) \
                    and not any(e.get("type_moteur") == "TURBO" for e in eng)
                if essence_v6 or mg[1] in {"JL", "JT"} and nb_cyl_tot(eng) == 4:
                    return ("Chrysler", "TorqueFlite 8 (850RE)")
                return ("ZF", "8HP")            # 8HP75 : V8, 3.0 EcoDiesel, 6 cylindres turbo
    if marque in {"Chrysler", "Dodge", "Jeep", "Ram"} and nom == "BVA 8 rapports" and eng \
            and not types_electriques(eng):
        berline = re.search(r"\b(300C?|charger|challenger)\b", texte, re.I)
        suv = re.search(r"grand cherokee|durango|\b1500\b", texte, re.I)
        if not (berline and annee >= 2012) and not (suv and annee >= 2014):
            return None
        if couple >= 800:
            return ("Chrysler", "TorqueFlite 8 (8HP90)")
        diesel = any(e.get("carburant") == "DSL" for e in eng)
        if nb_cyl_tot(eng) >= 8 or diesel:
            if berline and annee < 2015:
                return None   # V8 HEMI berlines : 5 rapports W5A580 jusqu'en 2014
            return ("Chrysler", "TorqueFlite 8 (8HP70)")
        if nb_cyl_tot(eng) == 6:
            return ("Chrysler", "TorqueFlite 8 (8HP45 / 845RE)")
        return None

    nb_cyl = max((e.get("nombre_cylindres") or 0 for e in eng), default=0)
    automatique = nom.startswith(("Steptronic", "BVA", "Geartronic"))

    # MINI : boîtes manuelles 6 rapports (MotoringFile)
    if marque.casefold() == "mini" and nom == "BVM 6 rapports" and eng and not types_electriques(eng):
        gen = (d.get("generation") or "").upper()
        var = d.get("variante") or ""
        sport = re.search(r"cooper s\b|john cooper works|\bJCW\b|\bSD\b", var, re.I)
        diesel = any(e.get("carburant") == "DSL" for e in eng)
        if re.fullmatch(r"R5[5-9]|R6[01]", gen) and 2006 <= annee <= 2015:
            if sport:
                return ("Getrag", "GS6-53BG")
            if diesel:
                return ("Getrag", "GS6-53DG") if annee >= 2010 else None
            return ("Getrag", "GS6-55BG")
        if gen in {"F54", "F55", "F56", "F57", "F60"} and 2014 <= annee <= 2024 and not diesel:
            if sport and gen in {"F54", "F60"} and re.search(r"john cooper works|jcw", var, re.I) \
                    and 2017 <= annee <= 2019:
                return ("Aisin", "BG6")
            if gen in {"F55", "F56", "F57"}:
                return ("Getrag", "GS6-59BG") if sport else ("Getrag", "GS6-59SG")
        return None

    # MINI et BMW à traction (plateformes UKL / FAAR) : Aisin 6, Aisin 8 (AWF8F35) ou Getrag 7DCT300 (2018+)
    mini = marque.casefold() == "mini"
    bmw_traction = marque in BMW_PROPULSION and RE_BMW_TRACTION.search(texte)
    if (mini or bmw_traction) and automatique and eng and not types_electriques(eng):
        gen = re.search(r"\b([RFUJ]\d\d)\b", texte)
        gen = gen.group(1).upper() if gen else ""
        # MINI One / Cooper R50 et cabriolet R52 (pas les Cooper S R53) : CVT ZF VT1F (MiniMania, MotoringFile)
        if mini and gen in {"R50", "R52"} and 2001 <= annee <= 2008 \
                and not any(e.get("carburant") == "DSL" for e in eng) \
                and not re.search(r"cooper s\b|john cooper works|\bJCW\b", d.get("variante") or "", re.I):
            return ("ZF", "VT1F (CVT)")
        if mini and re.fullmatch(r"R5[3-9]|R6[01]", gen) and 2005 <= annee <= 2015:
            return ("Aisin", "GA6F21 (6 rapports)")
        if (mini and gen in {"F54", "F55", "F56", "F57", "F60"}) or bmw_traction:
            if annee < 2014 or gen.startswith(("U", "J")):
                return None
            if annee >= 2018:
                return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)") if couple > 300 else ("Getrag", "7DCT300")
            if nb_cyl >= 4 and (gen in {"F54", "F60"} or bmw_traction) and annee >= 2015:
                return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)")
            return ("Aisin", "GA6F21 (6 rapports)")
        return None

    if marque == "Porsche" and nom.startswith("BVM") and eng:
        gen = (d.get("generation") or "").lower().strip()
        if gen == "986":
            return ("Porsche", "G86/20") if nom == "BVM 6 rapports" else ("Porsche", "G86 (5 rapports)")
        if gen in {"987", "987c"} and nom == "BVM 6 rapports":
            return ("Porsche", "G87")
        if gen == "996" and nom == "BVM 6 rapports":
            return ("Porsche", "G96")
        if gen == "997" and nom == "BVM 6 rapports":
            return ("Porsche", "G97")
        if gen == "991" and nom == "BVM 7 rapports":
            return ("Porsche", "G91")
        return None
    if marque == "Porsche" and nom.startswith("PDK") and couple:
        gen = (d.get("generation") or "").lower().strip()
        if gen in {"987", "987c"} and annee >= 2009 or gen in {"981", "981c", "982", "982c"}:
            return ("ZF", "7DT45 (PDK)")
        if gen in {"997", "991"} and 2008 <= annee <= 2019:
            return ("ZF", "7DT70 (PDK)") if couple > 500 else ("ZF", "7DT45 (PDK)")
        if gen == "970":
            return ("ZF", "7DT75 (PDK)")
        if gen == "971":
            return ("ZF", "8DT (PDK)")
        return None
    if marque == "Porsche" and re.search(r"cayenne", texte, re.I) and nom.startswith("Tiptronic S"):
        if re.search(r"\b9PA\b", texte) and 2002 <= annee <= 2010:
            return ("Aisin", "TR-60SN (09D)")
        if re.search(r"\b92A\b", texte) and 2010 <= annee <= 2017 and not types_electriques(eng) \
                and not re.search(r"hybrid", texte, re.I):
            return ("Aisin", "TR-80SD (0C8)")
        if re.search(r"\b9Y[AB0]\b", texte) and annee >= 2017:
            return ("ZF", "8HP")
        return None

    if marque in PSA_OPEL and nom == "BVM 6 rapports" and couple and couple <= 250 and annee >= 2017 \
            and essence_seule(eng) and not types_electriques(eng) and not RE_AUTO_SEULE.search(texte) \
            and not RE_PSA_SOUS_TRAITES.search(texte) \
            and (marque not in {"Opel", "Opel OPC", "Vauxhall"}
                 or re.search(r"corsa f|mokka b|astra (l|mk8)|crossland|grandland|combo e", texte, re.I)) \
            and max((e.get("cylindree_l") or 0 for e in eng), default=0) <= 1.5:
        return ("PSA", "MB6")
    if marque in {"Opel", "Opel OPC", "Vauxhall"} and nom in ("BVM 5 rapports", "BVM 6 rapports") and couple and eng \
            and not types_electriques(eng) and not RE_AUTO_SEULE.search(texte):
        gens = _generations_opel(texte)
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        if nom == "BVM 5 rapports":
            if couple <= 130 and cyl and cyl <= 1.7 and gens & OPEL_F13:
                return ("Opel", "F13")
            # 1,8 / 2,0 L des Vectra A / B et des Astra F : boîtes F18 / F20 (opelbook), non traitées ici
            if couple <= 200 and cyl and cyl <= 1.8 and gens & OPEL_F17 and not (
                    gens & {"corsa b", "tigra a"} and annee < 1998 or gens & {"kadett e", "vectra a"} and annee < 1989
                    or gens & {"vectra a", "vectra b"} and cyl > 1.6):
                return ("Opel", "F17 / F17+")
        elif 170 < couple <= 320 and annee >= 2004 and gens & OPEL_M32:   # petits moteurs : autres 6 rapports
            return ("Opel", "M32")
        return None

    if marque == "Ford" and nom in ("BVM 5 rapports", "BVM 6 rapports") and couple and eng \
            and not types_electriques(eng) and not RE_AUTO_SEULE.search(texte):
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        ess = all(e.get("carburant") == "ESS" for e in eng)
        turbo = any(e.get("type_moteur") == "TURBO" for e in eng)
        if nom == "BVM 5 rapports":
            if couple <= 185 and cyl <= 1.8 and mg in FORD_IB5:
                return ("Ford", "IB5")
            if couple <= 240 and cyl <= 2.5 and mg in FORD_MTX75 and not (mg == ("focus", "c346") and annee > 2015):
                return ("Ford", "MTX75")
            return None
        if couple <= 450 and mg in FORD_M66 and (abs(cyl - 2.5) < 0.05 or couple > 400):
            return ("Ford", "M66")
        if ess and turbo and cyl <= 1.5 and couple <= 350 and mg in FORD_B6P and annee >= 2017:
            return ("Ford", "B6 Plus")
        if ess and turbo and cyl <= 1.6 and couple <= 285 and mg in FORD_IB6 and annee >= 2012:
            return ("Ford", "IB6")
        if 240 <= couple <= 400 and cyl <= 2.5 and mg in FORD_MMT6:
            return ("Ford", "MMT6")
        return None

    if marque == "Honda" and nom.startswith("BVA") and eng and not types_electriques(eng) \
            and (re.search(r"\bpilot\b", texte, re.I) and 2015 <= annee <= 2020
                 or re.search(r"odyssey", texte, re.I) and 2017 <= annee <= 2019):
        return ("ZF", "9HP")
    if marque == "Honda" and nom == "CVT" and eng and essence_seule(eng) and not types_electriques(eng):
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        if mg == ("jazz", "gd") and couple <= 145 and 2001 <= annee <= 2008:
            return ("Honda", "CVT SWRA")
        if mg == ("jazz", "ge") and couple <= 145 and 2007 <= annee <= 2015:
            return ("Honda", "CVT SE5A")
        if mg in {("civic", "ep"), ("civic", "es")} and abs(cyl - 1.7) < 0.05 and couple <= 155:
            return ("Honda", "CVT SLYA")
        if mg in {("civic", "fc"), ("civic", "fk7")} and abs(cyl - 1.5) < 0.05 and couple <= 220 \
                and 2015 <= annee <= 2021:
            return ("Honda", "CVT MCKA")
        if mg == ("cr-v", "rw") and abs(cyl - 1.5) < 0.05 and couple <= 240 and 2016 <= annee <= 2023:
            return ("Honda", "CVT BRGA")
        return None

    # 722.7 : Classe A W168 / Vaneo
    if marque in MERCEDES and nom in ("5G-Tronic 5 rapports", "BVA 5 rapports") and couple and couple <= 205 \
            and (d.get("generation") or "").upper().strip() in {"W168", "W414"} and 1997 <= annee <= 2005:
        return ("Mercedes-Benz", "722.7")
    # ZF 5HP19 (« 01V » chez VW / Skoda, « 5HP19HL » chez Porsche) — gearboxlist « ZF 5HP19 »
    mg5 = ((d.get("modele") or "").casefold(), (d.get("generation") or "").upper().strip())
    if couple and couple <= 370 and nom.startswith(("BVA", "Tiptronic")) and eng and not types_electriques(eng) and (
            mg5 in {("passat", "B5"), ("superb", "3U"), ("phaeton", "3D")} and 1996 <= annee <= 2008
            or marque == "Porsche" and (mg5[1] in {"986", "987", "987C"} and annee <= 2008
                                        or mg5[1] == "996" and annee <= 2001)):
        return ("ZF", "5HP")
    # Saab 9-3 II : Aisin « AF40-6 » (= TF-80SC)
    if marque == "Saab" and nom == "BVA 6 rapports" and couple and couple <= 450 and re.search(r"9-3", texte) \
            and 2006 <= annee <= 2014:
        return ("Aisin", "TF-80SC (6 rapports)")
    # 8G-DCT (724.1) : MFA2 (W177 / W247 / C118 / H247 / X247), y compris hybrides rechargeables (« BVA 9 » générique)
    if marque in MERCEDES and (d.get("generation") or "").upper().strip() in {"W177", "W247", "C118", "H247", "X247"} \
            and annee >= 2019 and (nom == "8G-DCT 8 rapports" or nom.startswith("BVA") and types_electriques(eng)):
        return ("Mercedes-Benz", "8G-DCT (724.1)")
    # BMW hybrides rechargeables : ZF 8HP hybride (8P75PH…)
    if marque in BMW_PROPULSION and nom == "BVA 8 rapports" and types_electriques(eng) and annee >= 2015 \
            and (d.get("generation") or "").upper().strip() in {"F15", "F30", "F31", "G01", "G05", "G11", "G12", "G20",
                                                                "G21", "G30", "G31"}:
        return ("ZF", "8HP")
    # 722.6 (5G-Tronic) : Mercedes, Chrysler / Dodge / Jeep, Porsche 996 / 997 (années de gearboxlist)
    gen_u = (d.get("generation") or "").upper().strip()
    if (marque in MERCEDES and nom in ("5G-Tronic 5 rapports", "BVA 5 rapports")
            or marque in {"Chrysler", "Dodge", "Jeep", "Lancia"} and nom == "BVA 5 rapports"
            or marque == "Porsche" and nom == "Tiptronic S") and couple and couple <= 1000 \
            and gen_u in NAG1 and NAG1[gen_u][0] <= annee <= NAG1[gen_u][1] and not types_electriques(eng):
        return ("Mercedes-Benz", "5G-Tronic (722.6)")

    if marque == "Mercedes-Benz" and nom == "BVM 6 rapports" and couple and couple <= 440 and eng \
            and not types_electriques(eng) and (d.get("generation") or "").upper() in MB_716_6:
        return ("Mercedes-Benz", "716.6")

    # Ford (Europe / monde) : 6R80 puis 10R80 sur Ranger et Mustang (gearboxlist)
    if marque == "Ford" and nom.startswith("BVA") and couple and couple <= 800 and eng and not types_electriques(eng):
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())
        if mg in {("ranger", "t6"), ("ranger", "p703")}:
            return ("Ford", "10R80") if annee >= 2019 else ("Ford", "6R80")
        if mg == ("mustang", "s550"):
            return ("Ford", "10R80") if annee >= 2018 else ("Ford", "6R80")
    # Aisin TF-81SC (« AWF21 » chez Ford, « AW6A-EL » chez Mazda) : gearboxlist « TF-81SC »
    if marque in {"Ford", "Mazda", "Land Rover"} and nom == "BVA 6 rapports" and couple and couple <= 450 and eng \
            and not types_electriques(eng):
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").upper().strip())
        if mg in AISIN_TF81 and AISIN_TF81[mg][0] <= annee <= AISIN_TF81[mg][1]:
            return ("Aisin", "TF-81SC (6 rapports)")
    # Subaru Lineartronic (gearboxlist) : TR580 atmosphérique, TR690 renforcée pour les turbo
    if marque in {"Subaru", "Subaru STI"} and (nom == "CVT" or nom.startswith("BVA")) and couple and eng \
            and essence_seule(eng) and not types_electriques(eng) and annee >= 2009:
        gen = (d.get("generation") or "").upper().strip()
        turbo = any(e.get("type_moteur") == "TURBO" for e in eng)
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        if turbo and couple <= 400 and gen in {"VA", "VB", "VM", "VN", "SJ", "SK", "WM"}:
            return ("Subaru", "Lineartronic TR690")
        if not turbo and couple <= 250 and cyl <= 2.5 and annee >= 2011 \
                and gen in {"YA", "SJ", "SK", "SL", "GJ", "GK", "GU", "VM", "BM", "BN", "BW", "BR", "BS", "BT", "GP", "GT"}:
            return ("Subaru", "Lineartronic TR580")
        if not turbo and couple <= 250 and cyl <= 2.5 and 2009 <= annee <= 2011 and gen in {"YA", "BM", "BR"}:
            return ("Subaru", "Lineartronic TR690")
    # Mazda (listes gearboxlist)
    if marque == "Mazda" and nom.startswith("BVA") and couple and eng and re.search(r"cx-[679]0", texte, re.I) \
            and couple <= 550:
        return ("Mazda", "MM8AX-EC")      # CX-60 / 70 / 90, y compris hybrides légers
    if marque == "Mazda" and nom.startswith("BVA") and couple and eng and not types_electriques(eng):
        gen = (d.get("generation") or "").upper().strip()
        mod = (d.get("modele") or "").casefold()
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        diesel = any(e.get("carburant") == "DSL" for e in eng)
        if gen in {"NC", "ND", "SE3P"} and annee >= 2005 and couple <= 350:
            return ("Mazda", "SJ6A-EL")
        if re.search(r"cx-[679]0", mod) and couple <= 550:
            return ("Mazda", "MM8AX-EC")
        if gen == "BJ" and couple <= 150 and 1998 <= annee <= 2003:
            return ("Mazda", "F4A-EL")
        sky = gen in {"BM", "BP", "GJ/GL", "DK", "KE", "KF", "DM", "CX-50"} or gen == "CR / CW" and annee >= 2013
        if sky and annee >= 2012 and cyl <= 2.5:
            if 350 < couple <= 450 and gen in {"BM", "BP", "GJ/GL", "DM", "CX-50", "KE", "KF"}:
                return ("Mazda", "GW6A-EL (Skyactiv-Drive)")
            if diesel and cyl <= 1.8 and couple <= 300 and gen in {"BM", "BP", "DK", "DM"} and annee >= 2015:
                return ("Mazda", "EW6A-EL (Skyactiv-Drive)")
            if couple <= 350:
                return ("Mazda", "FW6A-EL (Skyactiv-Drive)")
        return None

    # Ford USA : 6R80 / 10R80 (propulsion) et 6F35 (traction, 4 cylindres)
    if marque == "Ford USA" and nom.startswith("BVA") and couple and couple <= 800 and eng \
            and not types_electriques(eng):
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())
        if mg in FORD_US_10R80 and FORD_US_10R80[mg][0] <= annee <= FORD_US_10R80[mg][1] and "10" in nom:
            return ("Ford", "10R80")
        if mg in FORD_US_6R80 and FORD_US_6R80[mg][0] <= annee <= FORD_US_6R80[mg][1]:
            return ("Ford", "6R80")
        if mg in FORD_US_6F35 and FORD_US_6F35[mg][0] <= annee <= FORD_US_6F35[mg][1] and couple <= 380 \
                and nb_cyl_tot(eng) <= 4 and "6" in nom:
            return ("Ford", "6F35")
        return None

    # GM récents : 9T50 / 9T65 (transversales), 8L45 / 8L90 / 10L80 (propulsion) — listes gearboxlist
    if marque in {"Chevrolet", "Chevrolet Corvette", "Cadillac", "GMC", "Buick"} and nom.startswith("BVA") \
            and couple and eng and not types_electriques(eng):
        t = texte.casefold()
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        if re.search(r"equinox|malibu", t) and annee >= 2017 and couple <= 380 and cyl <= 2.0 \
                or re.search(r"cruze", t) and "j400" in t and couple <= 380 \
                or re.search(r"blazer", t) and "c1xx" in t and nb_cyl_tot(eng) == 4 and couple <= 380:
            return ("GM", "9T50")
        if re.search(r"traverse|blazer|acadia|enclave", t) and "c1xx" in t and couple <= 480:
            return ("GM", "9T65")
        if re.search(r"silverado|tahoe|suburban|escalade|sierra|yukon", t) and "t1xx" in t and couple <= 800:
            return ("GM", "10L80")
        if "corvette" in t and re.search(r"\bc7\b", t) and couple <= 860:
            return ("GM", "8L90")
        if re.search(r"camaro", t) and "6e gén" in t and annee <= 2017 \
                or re.search(r"\b(ats|cts|ct6)\b", t) and re.search(r"alpha|omega", t) and 2015 <= annee <= 2019:
            if couple <= 420 and cyl <= 3.6:
                return ("GM", "8L45")
            if couple <= 860:
                return ("GM", "8L90")
    # GM propulsion / Cadillac (listes gearboxlist 6L50, 6L80, TF-80SC « AF40-6 »)
    if marque in {"Cadillac", "Chevrolet Corvette"} and nom == "BVA 6 rapports" and couple and eng \
            and not types_electriques(eng):
        t = texte.casefold()
        if "corvette" in t and re.search(r"\bc6\b", t) and couple <= 595:
            return ("GM", "6L80")
        if re.search(r"\bsts\b", t):
            if nb_cyl_tot(eng) == 8 and couple <= 595 and 2005 <= annee <= 2009:
                return ("GM", "6L80")
            if nb_cyl_tot(eng) == 6 and couple <= 450 and 2007 <= annee <= 2011:
                return ("GM", "6L50")
        if re.search(r"\bcts\b", t) and "sigma ii" in t and couple <= 450:
            return ("GM", "6L50")
        if re.search(r"\bbls\b", t) and couple <= 450 and 2005 <= annee <= 2010 \
                or re.search(r"\bsrx\b", t) and couple <= 450 and 2009 <= annee <= 2011:
            return ("Aisin", "TF-80SC (6 rapports)")      # « AF40-6 »
        return None
    # GM : 6T40 / 6T45 (transversales) ; 6L80 (Camaro 5)
    if marque in {"Opel", "Opel OPC", "Vauxhall", "Chevrolet", "Holden"} and nom == "BVA 6 rapports" and couple \
            and eng and not types_electriques(eng):
        t = texte.casefold()
        gens = _generations_opel(texte) | {g for g in GM_6T_AUTRES if re.search(rf"\b{re.escape(g)}\b", t)}
        if "antara" in t and annee >= 2010:
            gens.add("antara")
        if annee < 2011:
            gens.discard("cg")   # Captiva CG d'avant 2011 (C100) : autre boîte
        if marque == "Chevrolet" and re.search(r"camaro", t) and 2009 <= annee <= 2015 and couple <= 595:
            # Camaro 5 : 6L50 (V6, ≤ 450 Nm) ou 6L80 (V8) — les deux sont citées par gearboxlist
            return ("GM", "6L50") if nb_cyl_tot(eng) == 6 and couple <= 450 else ("GM", "6L80")
        if couple <= 240 and gens & GM_6T40:
            return ("GM", "6T40")
        if couple <= 315 and gens & GM_6T45 and not ("insignia a" in gens and annee < 2013):
            return ("GM", "6T45")
        if couple <= 450 and gens & OPEL_AF40 and marque in {"Opel", "Opel OPC", "Vauxhall"}:
            return ("Aisin", "TF-80SC (6 rapports)")      # « AF40-6 » chez GM / Opel
        if couple <= 450 and gens & {"j300", "jg / jh"} and marque in {"Chevrolet", "Holden"}:
            return ("Aisin", "TF-80SC (6 rapports)")      # Cruze J300 : « AF40-6 »
        return None

    if marque in {"Fiat", "Abarth", "Alfa Romeo", "Lancia"} and nom in ("BVM 5 rapports", "BVM 6 rapports") \
            and couple and eng and not types_electriques(eng) and not RE_AUTO_SEULE.search(texte):
        gen = (d.get("generation") or "").strip()
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)

        def dans(table):
            return gen in table and table[gen][0] <= annee <= table[gen][1]
        if couple <= 140 and cyl <= 1.6 and dans(FIAT_C514):
            return ("FPT", "C514")
        if nom == "BVM 5 rapports":
            if couple <= 206 and cyl <= 2.0 and dans(FIAT_C510):
                return ("FPT", "C510")
            return None
        if couple <= 350 and dans(FIAT_C635):
            return ("FPT", "C635")
        if 140 < couple <= 320 and dans(FIAT_C544):
            return ("Opel", "M32 (C544)")
        return None

    if marque in {"Hyundai", "Kia", "Kia GT"} and nom.startswith("BVA") and couple and eng \
            and not types_electriques(eng):
        gen = ((d.get("generation") or "").split() or [""])[0].upper()
        gen = "PD" if gen == "PDE" else gen
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        turbo = any(e.get("type_moteur") == "TURBO" for e in eng)
        diesel = any(e.get("carburant") == "DSL" for e in eng)
        if couple <= 156 and cyl <= 1.6 and gen in HK_A4CF1 and 2005 <= annee <= 2019 and not turbo \
                and (nom == "BVA 4 rapports" or gen not in HK_A6GF1):
            return ("Hyundai", "A4CF1")
        if couple <= 216 and cyl <= 2.0 and gen in HK_A6GF1 and not turbo and not diesel:
            return ("Hyundai", "A6GF1")
        if couple <= 235 and cyl <= 2.4 and gen in HK_A6MF1 and not turbo:
            return ("Hyundai", "A6MF1")
        if couple <= 265 and cyl <= 2.4 and gen in HK_A6MF2 and (not turbo or diesel):
            return ("Hyundai", "A6MF2")
        if couple <= 310 and gen in HK_A6LF1 and nb_cyl_tot(eng) == 6 and not diesel and annee >= 2009:
            return ("Hyundai", "A6LF1")
        if couple <= 400 and gen in HK_A6LF2 and annee >= 2009:
            return ("Hyundai", "A6LF2")
        return None

    if marque in {"Hyundai", "Hyundai N", "Kia", "Kia GT"} and nom == "BVM 6 rapports" and couple and eng \
            and not types_electriques(eng):
        gen = ((d.get("generation") or "").split() or [""])[0].upper()
        gen = "PD" if gen == "PDE" else gen
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        modele = (d.get("modele") or "").casefold()
        # 170 Nm (172 Nm selon l'introduction de la page gearboxlist : 1.0 T-GDi)
        if couple <= 172 and cyl <= 1.6 and gen in HK_M6CF1 and not (gen == "AM" and annee < 2011):
            return ("Hyundai", "M6CF1")
        if 172 < couple <= 275 and cyl <= 2.4 and annee >= 2010 and gen in HK_M6CF3 \
                and not (gen in {"LM", "SL"} and annee < 2013) and not (gen == "YB" and "rio" in modele):
            return ("Hyundai", "M6CF3 / M6CF4")
        if 300 < couple <= 400 and gen in HK_M6GF2 and not (gen == "CM" and annee < 2009) \
                and not (gen == "PD" and "i30" not in modele):
            return ("Hyundai", "M6GF2")
        return None

    if marque in BMW_PROPULSION and nom == "BVM 6 rapports" and couple and eng and not types_electriques(eng) \
            and (d.get("generation") or "").upper().split("/")[0].strip() in BMW_ZF_S6 and marque != "Alpina" \
            and not (marque == "BMW M" and not re.search(r"\bM3\b", texte)) and not re.search(r"\b(GTS|CSL)\b", texte):
        if 200 <= couple <= 370 and marque != "BMW M":    # M3 E46 / E9x : GS6-53BZ (Wikipedia)
            return ("ZF", "S6-37 (GS6-37)")
        if 370 < couple <= 600 or marque == "BMW M" and couple <= 600:
            return ("ZF", "S6-53 (GS6-53)")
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

    if marque in PSA_OPEL - {"Opel", "Opel OPC", "Vauxhall"} and nom.startswith("BVM") and eng \
            and not types_electriques(eng) and not RE_PSA_SOUS_TRAITES.search(texte) and not RE_AUTO_SEULE.search(texte):
        cyl_l = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        # MA : moteurs TU / DV ; les 1,6 L d'avant 2000 sont des XU (boîte BE)
        if nom == "BVM 5 rapports" and annee >= 1986 and couple and couple <= 160 and cyl_l \
                and (cyl_l <= 1.5 or (cyl_l <= 1.6 and annee >= 2000)):
            return ("PSA", "MA/5")
        if nom == "BVM 5 rapports" and 2000 <= annee < 2019 and couple and 160 < couple <= 250:
            return ("PSA", "BE4/5")
        if nom == "BVM 6 rapports" and 2004 <= annee < 2018 and couple and couple > 300:
            return ("PSA", "ML6C")
        return None
    if marque in PSA_OPEL:
        if nom == "EAT8 8 rapports" and annee >= 2017:
            return ("Aisin", "EAT8 ATN8 (AWF8G30)" if couple and couple <= 300 else "EAT8 AMN8") if couple else None
        if nom == "EAT6 6 rapports" and annee >= 2013:
            return ("Aisin", "EAT6 AT6 (TF-71SC)" if couple <= 300 else "EAT6 AM6") if couple else None
        # au-delà de 210 Nm, PSA montait l'Aisin TF-80SC « AM6 » (gearboxlist « TF-80SC ») sur ses grands modèles
        mg_p = ((d.get("modele") or "").casefold(), (d.get("generation") or "").upper().strip())
        if nom == "AL4 4 rapports" and couple and 210 < couple <= 450 and mg_p in PSA_AM6 \
                and PSA_AM6[mg_p][0] <= annee <= PSA_AM6[mg_p][1]:
            return ("Aisin", "TF-80SC (6 rapports)")
        if nom == "AL4 4 rapports" and couple and couple <= 210:   # AL4 : 210 Nm maximum
            return ("PSA / Renault", "AL4 (DPO)")
        return None

    if marque in RENAULT and nom == "BVA 4 rapports" and couple and couple <= 190 and eng \
            and max((e.get("cylindree_l") or 0 for e in eng), default=0) <= 2.0 \
            and ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold()) in RENAULT_AD4:
        a, b = RENAULT_AD4[((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())]
        if a <= annee <= b:
            return ("Renault", "AD4")
    if marque in RENAULT and nom == "BVA 4 rapports" and couple and couple <= 210 and 1998 <= annee <= 2011 \
            and ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold()) in RENAULT_DP0:
        return ("PSA / Renault", "AL4 (DPO)")
    if marque in RENAULT and nom.startswith("BVM") and eng and not types_electriques(eng) \
            and not RE_AUTO_SEULE.search(texte) and not re.search(r"twingo.*\bAH\b", texte, re.I):
        cyl_l = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        mg = ((d.get("modele") or "").casefold(), (d.get("generation") or "").casefold())
        if nom == "BVM 5 rapports" and annee >= 2001 and couple and couple <= 160 and cyl_l and cyl_l <= 1.6:
            return ("Renault", "JH3")
        if nom == "BVM 5 rapports" and annee >= 2001 and couple and 160 < couple <= 200 and cyl_l and cyl_l <= 2.0 \
                and mg in RENAULT_JR5:
            return ("Renault", "JR5")
        if nom == "BVM 6 rapports" and couple and cyl_l:
            if couple <= 240 and cyl_l <= 2.0 and mg in RENAULT_TL4 and annee >= RENAULT_TL4[mg]:
                return ("Renault", "TL4")
            if 240 < couple <= 320 and cyl_l <= 1.9 and mg in RENAULT_ND4 and RENAULT_ND4[mg][0] <= annee \
                    <= RENAULT_ND4[mg][1]:
                return ("Renault", "ND4")
            if mg in {("koleos", "hy"), ("koleos", "hzg")} and couple <= 380 and cyl_l <= 2.5:
                return ("Renault", "ND8")
            if 320 < couple <= 400 and cyl_l <= 2.0 and mg in RENAULT_PK4 and RENAULT_PK4[mg][0] <= annee \
                    <= RENAULT_PK4[mg][1]:
                return ("Renault", "PK4")
            if couple <= 320 and cyl_l <= 3.0 and mg in RENAULT_PK6 and RENAULT_PK6[mg][0] <= annee \
                    <= RENAULT_PK6[mg][1]:
                return ("Renault", "PK6")
        return None
    if marque in RENAULT:
        if nom == "EDC 6 rapports" and annee >= 2010 and couple:
            # 6DCT250 jusqu'à ≈ 280 Nm chez Renault (go4trans : Clio / Mégane 1.5 dCi)
            return ("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)" if couple <= 280 else "6DCT450 (PowerShift MPS6 / EDC DW6)")
        if nom == "EDC 7 rapports" and annee >= 2015 and couple and couple <= 300:
            return ("Getrag", "7DCT300")
        return None

    if marque in FORD and nom == "Powershift 6 rapports" and couple:
        return ("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)" if couple <= 250 else "6DCT450 (PowerShift MPS6 / EDC DW6)")

    if marque in {"Alfa Romeo"} and nom == "BVA 8 rapports" and re.search(r"giulia|stelvio", texte, re.I) \
            and annee >= 2015:
        return ("ZF", "8HP")
    if marque == "Maserati" and nom == "BVA 8 rapports" and re.search(r"ghibli|quattroporte|levante", texte, re.I) \
            and annee >= 2013:
        return ("ZF", "8HP")
    if marque in JLR and re.search(r"evoque|discovery sport|e-pace", texte, re.I) and automatique and annee >= 2014:
        # 3 cylindres 1.5 (2020+) : Aisin AWF8F35 ; sinon ZF 9HP
        if annee >= 2020 and nb_cyl == 3:
            return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)")
        return ("ZF", "9HP")
    if marque == "Volvo" and nom in ("BVM 5 rapports", "BVM 6 rapports") and couple and eng \
            and not types_electriques(eng):
        gen = (d.get("generation") or "").upper()
        cyl = max((e.get("cylindree_l") or 0 for e in eng), default=0)
        if gen in VOLVO_FORD and VOLVO_FORD[gen][0] <= annee <= VOLVO_FORD[gen][1] \
                and not (gen == "P2" and not re.search(r"xc90", texte, re.I)):   # P2 : seul le XC90 est cité
            if nom == "BVM 5 rapports" and gen == "P1-C1":
                if couple <= 185 and cyl <= 1.8:
                    return ("Ford", "IB5")
                if couple <= 240:
                    return ("Ford", "MTX75")
            if nom == "BVM 6 rapports" and couple <= 450 and cyl <= 2.5 and (abs(cyl - 2.5) < 0.05 or couple > 400):
                return ("Ford", "M66")
        return None
    if marque == "Land Rover" and nom == "BVM 6 rapports" and couple and couple <= 450 and eng \
            and all(e.get("carburant") == "DSL" for e in eng) and not types_electriques(eng) \
            and re.search(r"\b(L359|L538|L550)\b", texte):
        return ("Ford", "M66")
    # Volvo hybrides 8 rapports (gearboxlist « Aisin TG-81SC » / « TG-81SD ») : SPA rechargeables (T6 / T8 /
    # Polestar Engineered) → TG-81SD ; SPA micro-hybrides B4 / B5 / B6 et XC40 B4 (1re phase) / B5 → TG-81SC
    if marque == "Volvo" and automatique and eng and types_electriques(eng) and "8 rapports" in nom \
            and not all(e.get("type_moteur") == "ELEC" for e in eng):
        gen = (d.get("generation") or "").upper().strip()
        var = str(d.get("variante") or "")
        if gen == "SPA" and annee >= 2015:
            if re.search(r"\b(T6|T8)\b|polestar|twin engine|plug-in|recharge", var, re.I):
                return ("Aisin", "TG-81SD (AWF8G55)")
            if re.search(r"\bB[456]\b", var):
                return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)")
        if gen == "CMA" and (re.search(r"\bB5\b", var) or re.search(r"\bB4\b", var) and annee <= 2021):
            return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)")
        return None
    if marque == "Volvo" and automatique and eng and not types_electriques(eng):
        n = int(m.group(1)) if (m := re.search(r"(\d) rapports", nom)) else 0
        if n == 8 and annee >= 2014:
            return ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)")
        # TF-80SC : 5 / 6 cylindres et 8 cylindres, puis 4 cylindres Drive-E (2014+) ; les 4 cylindres d'origine Ford
        # d'avant 2014 recevaient la PowerShift Getrag (non traitée ici)
        if n == 6 and 2005 <= annee < 2019 and (nb_cyl >= 5 or annee >= 2014):
            return ("Aisin", "TF-80SC (6 rapports)")
        return None
    if marque in {"Fiat", "Abarth", "Alfa Romeo", "Lancia"} and nom == "TCT 6 rapports" and annee >= 2010 \
            and (not couple or couple <= 350) and not re.search(r"hybrid", texte, re.I):   # 1.5 Hybrid : DCT 7 rapports
        return ("FPT", "C635 DDCT (TCT)")
    cyl_l = max((e.get("cylindree_l") or 0 for e in eng), default=0)
    essence = all(e.get("carburant") == "ESS" for e in eng) and eng
    if marque in {"Nissan", "Mitsubishi"} and nom == "CVT" and couple and not (
            marque == "Mitsubishi" and not re.search(r"asx|outlander|lancer|colt|mirage|space star|eclipse cross",
                                                     texte, re.I)):
        if marque == "Nissan" and re.search(r"qashqai|x-trail", texte, re.I) and annee >= 2021:
            return ("Jatco", "CVT-X JF022E") if couple <= 330 else None
        if annee >= 2012:
            if couple <= 160:
                return ("Jatco", "CVT7 JF015E")
            return ("Jatco", "CVT8 JF016E") if couple <= 250 else ("Jatco", "CVT8 JF017E") if couple <= 380 else None
        if 2005 <= annee < 2012 and couple <= 250 and cyl_l >= 1.6:
            return ("Jatco", "CVT JF011E")
        return None
    if marque in {"Toyota", "Lexus"} and nom == "CVT" and cyl_l and essence and not types_electriques(eng):
        if annee >= 2018 and abs(cyl_l - 2.0) < 0.05:
            return ("Toyota", "Direct Shift-CVT K120")
        if 2013 <= annee and abs(cyl_l - 2.0) < 0.05:
            return ("Toyota", "CVT K114")
        if 2013 <= annee and (abs(cyl_l - 1.8) < 0.05 or abs(cyl_l - 1.2) < 0.05):
            return ("Toyota", "CVT K313")
        if 2004 <= annee <= 2011 and 2.0 <= cyl_l <= 2.5:
            return ("Toyota", "CVT K111")
    # Nissan : boîtes manuelles Renault-Nissan JR5 et ND4 (listes gearboxlist)
    if marque == "Nissan" and nom in ("BVM 5 rapports", "BVM 6 rapports") and couple and eng \
            and not types_electriques(eng):
        gen = (d.get("generation") or "").upper().strip()
        if nom == "BVM 5 rapports" and couple <= 200 and cyl_l <= 2.0 and gen in {"F15", "E11", "E12", "J10"} \
                and annee >= 2006:
            return ("Renault", "JR5")
        if nom == "BVM 6 rapports" and 240 < couple <= 320 and cyl_l <= 1.9 \
                and (gen == "J10" and 2011 <= annee <= 2013 or gen == "J11" and 2013 <= annee <= 2018):
            return ("Renault", "ND4")
    # Toyota / Lexus : automatiques Aisin U660E, A750, AB60, AC60 (listes gearboxlist)
    if marque in {"Toyota", "Toyota USA", "Lexus"} and nom.startswith("BVA") and couple and eng \
            and not types_electriques(eng):
        gen = (d.get("generation") or "").upper().strip()
        if gen in TOYOTA_U660E and TOYOTA_U660E[gen][0] <= annee <= TOYOTA_U660E[gen][1] and couple <= 400 \
                and cyl_l <= 3.5:
            return ("Aisin", "U660E")
        if gen in {"SEQUOIA II", "TUNDRA II"} and 450 < couple <= 700:
            return ("Aisin", "AB60E / AB60F")
        if gen in TOYOTA_A750 and TOYOTA_A750[gen][0] <= annee <= TOYOTA_A750[gen][1] and couple <= 450 \
                and cyl_l <= 4.7:
            return ("Aisin", "A750E / A750F")
        if gen in {"AN120", "TACOMA III"} and annee >= 2015 and couple <= 420:
            return ("Aisin", "AC60E / AC60F")
    # Toyota essence : petites CVT K410 / K411 / K310 et automatique Aisin U341E (listes gearboxlist)
    if marque in {"Toyota", "Toyota USA"} and (nom == "CVT" or nom.startswith("BVA")) and cyl_l and essence \
            and couple and not types_electriques(eng):
        gen = (d.get("generation") or "").upper().strip()
        if gen == "XP130" and cyl_l <= 1.05 and couple <= 120 and 2010 <= annee <= 2019 \
                or gen == "XP90" and cyl_l <= 1.35 and couple <= 120 and 2005 <= annee <= 2010:
            return ("Toyota", "CVT K410")
        if (gen == "XP130" and 2011 <= annee <= 2017 or gen == "P120" and 2010 <= annee <= 2015) \
                and cyl_l <= 1.35 and couple <= 140:
            return ("Toyota", "CVT K411")
        if gen == "XP110" and cyl_l <= 1.5 and couple <= 145 and 2007 <= annee <= 2016:
            return ("Toyota", "CVT K310")
        if gen in TOYOTA_U341E and TOYOTA_U341E[gen][0] <= annee <= TOYOTA_U341E[gen][1] and cyl_l <= 1.8 \
                and couple <= 175:
            return ("Aisin", "U341E")
        return None
    if marque in {"Toyota", "Lexus"} and nom == "CVT":
        return None
    if marque in {"Hyundai", "Hyundai N", "Kia", "Kia GT"} and nom == "DCT 7 rapports" and couple:
        if couple <= 220:
            return ("Hyundai", "7DCT D7GF1")
        if couple <= 340:
            return ("Hyundai", "7DCT D7UF1")
        return None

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
