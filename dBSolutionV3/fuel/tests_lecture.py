from django.test import SimpleTestCase

from .lecture_ticket import analyser_texte


class LectureTicketTests(SimpleTestCase):
    def test_numero_de_pompe_pas_pris_pour_les_litres(self):
        r = analyser_texte("POMPE 7\nLITRES\n41,37\nPRIX/L\n1,759\nMONTANT EUR\n72,77")
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (41.37, 1.759, 72.77))

    def test_ticket(self):
        r = analyser_texte("TOTAL TICKET 1 ARTICLE\nPompe 7 SP95-E10\n41,37 L x 1,759 EUR/L\nTOTAL TTC 72,77 EUR\nTVA 21% 12,63")
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (41.37, 1.759, 72.77))
        self.assertEqual(r["station"], "")   # « TOTAL TICKET / TOTAL TTC » n'est pas la station TotalEnergies

    def test_afficheur_ordre_libre(self):
        r = analyser_texte("Montant\n72.77\nLitres\n41.37\nPrix/Litre\n1.759\n7")
        self.assertEqual((r["quantite"], r["prix_unitaire"]), (41.37, 1.759))

    def test_station_total(self):
        r = analyser_texte("TotalEnergies\nPompe n° 7\nDiesel B7\n38.20 L\nPrix 1,689 €/L\nMontant 64,52 €")
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["station"]), (38.2, 1.689, "TotalEnergies"))

    def test_quantite_incoherente_retiree(self):
        r = analyser_texte("Pompe 7\nLitres\n7\nTotal 72,77 EUR")
        self.assertIsNone(r["quantite"])
        self.assertIsNone(r["prix_unitaire"])
        self.assertEqual(r["prix_total"], 72.77)

    def test_e85_prix_sous_50_centimes(self):
        r = analyser_texte("CENTRE LECLERC\nSTATION\nDate 21-04-2019 16:32\nPompe 2 E85\nVolume 45.89 \u2113\n"
                           "Prix \u20ac 0.487/\u2113\nTOT TTC \u20ac 22.35\nTVA 20.00 % \u20ac 3.72\nNet \u20ac 18.63")
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (45.89, 0.487, 22.35))

    def test_recharge(self):
        r = analyser_texte("Ionity\nEnergie 35,40 kWh\n0,59 EUR/kWh\nTotal 20,89 EUR", "recharge")
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (35.4, 0.59, 20.89))


TICKET_BOUTIQUE = """TotalEnergies
Relais de Wavre
Chaussée de Bruxelles 245
1300 Wavre
Tél. +32 10 22 33 44
TVA BE 0403.063.902
12/11/2026 08:41
Pompe 7 SP95-E10
41,37 L x 1,759 EUR/L      72,77
ADBLUE
10,00 L x 0,899 EUR/L       8,99
CAFE GRAND           2 x 1,90   3,80
TOTAL TTC                 85,56 EUR
TVA 21%                   14,85"""


class LectureTicketArticlesTests(SimpleTestCase):
    def test_carburant_adblue_boutique(self):
        r = analyser_texte(TICKET_BOUTIQUE)
        # Sous-total carburant (pas le total du ticket)
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (41.37, 1.759, 72.77))
        self.assertEqual(r["adblue"], {"quantite": 10.0, "prix_unitaire": 0.899, "montant": 8.99})
        self.assertEqual(r["total_ticket"], 85.56)
        self.assertEqual(r["autres_montant"], 3.8)
        self.assertEqual(r["carburant"], "ESSENCE95")

    def test_station_adresse_pays(self):
        r = analyser_texte(TICKET_BOUTIQUE)
        self.assertEqual(r["station"], "TotalEnergies")
        self.assertEqual(r["adresse"], "Chaussée de Bruxelles 245, 1300 Wavre")
        self.assertEqual(r["pays"], "BE")

    def test_ticket_allemand(self):
        r = analyser_texte("ARAL Tankstelle\nHauptstraße 12\n52066 Aachen\nUSt-IdNr DE 123456789\n"
                           "Super E10  45,12 l * 1,859 EUR/l   83,88\nSumme EUR 83,88")
        self.assertEqual((r["quantite"], r["prix_total"], r["pays"]), (45.12, 83.88, "DE"))
        self.assertEqual(r["adresse"], "Hauptstraße 12, 52066 Aachen")
        self.assertIsNone(r["autres_montant"])

    def test_lavage_hors_carburant(self):
        r = analyser_texte("Shell\nDIESEL\n38,20 L  1,689 €/L  64,52\nLavage Premium  12,00\nTotal  76,52")
        self.assertEqual((r["quantite"], r["prix_total"], r["autres_montant"]), (38.2, 64.52, 12.0))
        self.assertEqual(r["pays"], "")   # rien ne permet de déterminer le pays : champ laissé tel quel


# Texte réel lu par Tesseract (fra, une colonne) sur un ticket Esso de Huldange (Luxembourg)
TICKET_ESSO_OCR = """T.C. BREVER Sarl
ESSO SHOP
RTE DE STAVELOT 7
L-9964 HULDANGE
TEL. 00352/99,85.64.36
esso.stationébrever lu
We're drivers too
TICKET CLIENT
TRANSACTION’ ACCEPTEE
Date 25-10-2026 14:15:20
Pompe 2 Super plus
Vol 10:53: £
Pt € 1.901/2
TOTAL € 20.02
TVA 17.00 % ec 2291
Net Cab T
MASTERCARD OD
518272+xkxxxx2608
Numéro d'ordre PAN 01
STAN 982854
Code d'’autor., 145748"""


class LectureTicketOcrTests(SimpleTestCase):
    def test_ticket_esso_luxembourg(self):
        r = analyser_texte(TICKET_ESSO_OCR)
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (10.53, 1.901, 20.02))
        self.assertEqual(r["date"], "2026-10-25")
        self.assertEqual(r["carburant"], "ESSENCE98")
        self.assertEqual(r["station"], "Esso")
        self.assertEqual(r["pays"], "LU")
        self.assertEqual(r["adresse"], "RTE DE STAVELOT 7, L-9964 HULDANGE")

    def test_heure_non_modifiee(self):
        from .lecture_ticket import normaliser_ocr
        self.assertEqual(normaliser_ocr("Date 25-10-2026 14:15:20"), "Date 25-10-2026 14:15:20")
        self.assertEqual(normaliser_ocr("Vol 10:53: £"), "Vol 10.53 l")


# Même ticket lu par Tesseract.js (navigateur) : la virgule de 10.53 a disparu
TICKET_ESSO_OCR_NAVIGATEUR = """T.C. BREVER Sarl
ESSO SHOP
PTE DE STAVELOT 7
L-9964 HULDANGE
TEL. 00352/99.,85.64.36
Date 25-10-2026 14:15:20
Pompe 2       Super plus
Vol              1053: $
Pr             € 1.901/2
TOTAL            €:20.02
TVA    17.00 %    € 2,91
Net              GET"""


class LectureTicketOcrNavigateurTests(SimpleTestCase):
    def test_quantite_calculee_depuis_prix_et_total(self):
        r = analyser_texte(TICKET_ESSO_OCR_NAVIGATEUR)
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (10.53, 1.901, 20.02))
        self.assertEqual(r["pays"], "LU")

    def test_faux_couple_rejete(self):
        # 10.00 × 2.00 ≈ 20.02 ne doit pas l'emporter sur le prix étiqueté 1.901 €/L
        r = analyser_texte("Volume 10.00\\nTVA 2.00\\nPrix € 1.901/l\\nTOTAL € 20.02")
        self.assertEqual((r["quantite"], r["prix_unitaire"]), (10.53, 1.901))



# Le même ticket lu par Tesseract.js à 3 résolutions (2000, 1600, 1400 px) : lectures très différentes
TICKETS_ESSO_RESOLUTIONS = {
 "2000": "TC. BREVER Sarl\n\nESSO SHOP\n\nPTE DE STAVELOT 7\n\nL-9964 HULDANGE\n\nTEL. 00352/99,85.64.36\n\nesso .station@brever.lu\nWe're drivers too.\n\nTICRET CLIENT\nTRANSACTION’ ACCEPTEE\nDate 25-10-2026 14:15:20\nPompe 2       Super plus\nVol              107535?\nPr             € 1.901/2\nTOI AL            € 20:02\nTVA    1700    < 220\nNet              CAE\nMASTERCARD            OD\n518272xxxxxkx2608\nNuméro d'ordre PAN    O1\nCarte Traité via la puce\nAutorisation    En ligne\n\nCode secret vérifié\nSTAN              982854\nId. commerce, xxxxxx10189\n+ Cocé dancor.     145748 :\nAccepté\n: AID       A0000000041010\nAC      8527F96488B5SF088\nVENTE\nVeuillez garder cette\ncopie\nNuméro station      0125\nNo, ticket    0410520089\n51-651989-83595463\n_ Merci et au revoir.\n\n",
 "1600": "T.C. BREVER Sarl\nESSO SHOP\nRTE DE STAVELOT 7\nL-9964 HULDANGE\nTEL. 00352/99,85.64,36\nesso.stationébrever lu\nWe're drivers too\nTICKET CLIENT\nTRANSACTION’ ACCEPTÉE\nDate 25-10-2026 14:15:20\nPompe 2       Super plus\nVol          10:53: £\nPt             € 1.901/£\nTOTAL            € 20.02\nTVA    17.00 %&    2291\nNet              CET\nMASTERCARD            OD\n518272+xkxxxx2608\nNuméro d'ordre PAN    01\nCarte Traité via la puce\nAutorisation    En ligne\nCode secret vérifié\nSTAN              982854\nId, commerce, xxkk+xx19189\n. Code d’autor.,     145748 :\nAccepté\nAUD       A0000000041010\nAC      8527F96488B5F088\nVENTE\nVeuillez garder cette\ncopie\nNuméro station      0125\nNo, ticket    0410520089\n51-651989-83595463\n Merci ét au revoir.\n\n",
 "1400": "T.C. BREVER Sarl\nESSO SHOP\nRTE DE STAVELOT 7\nL-9964 HULDANGE\nTEL. 00352/99.85.64,36\nesso .stationä@brever .lu\nWe're drivers too.\nTICKET CLIENT\nTRANSACTION’ ACCEPTEE\nDate 25-10-2026 14:15:20\nPompe 2      Super plus\nVol                        1053;\nPr                € 1.901/?\nTOI AL            € 20.02\nTVA     1200     Cr 2491\nNet              > ARC\nMASTERCARD              OD\n518272xx4%xx2608\nNuméro d'ordre PAN    01\nCarte Traité via la puce\nAutorisation    En ligne\nCode secret vérifié\nSTAN              982854\nId, commerc, xxkxkxxx19189\n. Code d’autor.,     145748\nAccepté\nAUD       A0000000041010\nAC      8527F96488B5F088\nVENTE\nVeuillez garder cette\ncopie\nNuméro station      0125\nNo, ticket    0410520089\n51-651989-83595463\n_ Merci et au revoir\n\n"
}


class LectureTicketResolutionsTests(SimpleTestCase):
    def test_toutes_les_lectures(self):
        for h, texte in TICKETS_ESSO_RESOLUTIONS.items():
            with self.subTest(resolution=h):
                r = analyser_texte(texte)
                self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (10.53, 1.901, 20.02))
                self.assertEqual(r["pays"], "LU")
                self.assertIn("HULDANGE", r["adresse"])
                self.assertIn("STAVELOT", r["adresse"])



# Ticket Q8 Huldange (Luxembourg) avec cigarettes, lu par Tesseract.js : ligne carburant très abîmée
# (« 21.1) … 28 EUR/1 »), montant carburant lisible seulement dans le tableau TVA (36,48)
TICKETS_Q8 = {
 "2000": "e-.                          sh@p\n8\nse\n%                       Q8 - STATION                                 j\nne,                            Huldange II\n+                           QP D'Schnett 18\n;                                9964 Huldange II                                           sc\n0bj .-No.: 0000306608                                     -\nT8}. 00452 - 26908456                                     *\nRecu No, 7 \\4B/021 UQ002 17.11.2020 14:33                    #\n+   B HIQ SU            6,48 EUR E*\n+P:08/1     21.1)        28 EUR/1        '\n25894 LUCKY STRIKE RED 1   18,30 EUR #A\n3 Pc      6,10 EUR/Pc       #                        ,\nHantant tntsl    RAR!\nMontant total      64,18 ELR\nType       Net     TVA     Brut\nA: 0,00       8,30      0,0        18,30\nE:17,00%    31,18    5,90    36,48                     4\nlotä]       49,48     5,30     54,78                          È\nVe Te        DEBI   AST K  D Cal ta Î 1658\nXXXXXXXXXXXX 156 1\n17,11,2026                   14:33:02\nTrm-Id:                   21416879\nAID:                 A0000000041010\nTrx, Seq-No:                120220\nTrx. Ref-No:             1094735814\nAca-Id:                        00998100700\nTotäl-EFT EUR:                       54,78\nÉpargnez avec l'app Q8 pour vos\npleins et achats, TOl8chargez l'app @\nou prenez votre carte en magasin\net inscrivez-vous sur smiles,aqB.be\nMerci et a bientft !\nL”\nL\nmi\n\n",
 "1600": "e                               sh@p                              X\n:\n:                           Q8 - STATION\nÀ                               Huldange 1\nQP D Schmett 18\n9964 Huldange II                                          de\nN       0003006                                                                                -\n0352 - 26908458                                     4\n# |         1             2377708\nRecu No, 214B/021/00002 17.11.2020 14:33                      #\n+   B HI            ,48 EUR E*\n+P:08/1    21,11      28 EUR/1      à\n5894   KY STRIKE RED 1 16,30 EUR A\n3 P      6,10 EUR/Pc      #\nHantont trial     F1 7Q CP\nMontant tota      5 78 EUR\nDE         Net      TVA      Brut\nÀ   00X     8,30     0,00     18,30\nX     31,18     5,30     36,48\nta     49,4    5,30    54,78\nente     DEBIT MASTERCARD contact less\nXXXXXXXXXXXX 1561\n17.11.2026                      14:33:02\nTrm-Td:                           21416879\nAID:                     A0000000041010\nTrx, Seq-No:               120220\nTrx. Ref-No:             710947358134\nAca-Id:                 009998100700\nTotal-EFT EUR                 54,78\nÉpargnez avec l'app 08 pour vos\npleins et achats, TOlächargez l'app Q8\nou prenez votre carte en magasin\net inscrivez-vous sur sniles,a8.be\nMerci et a bientft !\n%\nLi\nmi\n\n"
}


class LectureTicketQ8Tests(SimpleTestCase):
    def test_carburant_separe_des_cigarettes(self):
        for h, texte in TICKETS_Q8.items():
            with self.subTest(resolution=h):
                r = analyser_texte(texte)
                self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (21.11, 1.728, 36.48))
                self.assertEqual((r["total_ticket"], r["autres_montant"]), (54.78, 18.3))
                self.assertEqual(r["date"], "2026-11-17")      # « 17.11.2020 » mal lu une fois, 17.11.2026 deux fois
                self.assertIn("9964 Huldange II", r["adresse"])
                self.assertIn("18", r["adresse"])

    def test_pays_par_indicatif_sans_plus(self):
        self.assertEqual(analyser_texte(TICKETS_Q8["1600"])["pays"], "LU")   # « 0352 - 26908458 »



# Lectures par Tesseract.js avec le dictionnaire du navigateur (4.0.0_best_int), photo réduite à 2000 px
LECTURES_NAVIGATEUR = {
 "q8_nav": "Er                               sh@p\na.\nue 7\n4                             Q8 - STATION                                       ;\nga                            Huldange II                                              .\nse                           OP D'Schmett 18\n9964 Huldange II                                           ps\nObj.-No.: 0000306605                                                            -\nf    10352 - 26908456                                              5\nReou Nos 714B/021/00002-17,11.2026 14:33                         /\nk(   B HI   |          1D,46 EUR E*\n*P:08/1   € Lesb ll    28 EUR/!     +\n25894 LUCKY STRIKE RED 1   16,30 EUR #A\n3 Pc     6,10 EUR/Pc      #\nManta  tata]     CA ]  |\nMontant tota|      54,18 EUR\nlype       Net     TVA     Brut\nA: 0,00%     8,30     0,00     18,30\nE:17,00%     31,18      5,30      36,48                            ;\nTotal        49,48      5,30      54,78                                 3\nVente      DEBI  (ASTERCARD conta t less\nXXXXXXXXXXXX 156 1\n17.11.2026                       14:33:02\nTrm-[d:                      21416879\nAID:                        A0000000041010\nTrx, Seg-No:                120220\nTrx. Ref-No:                   710947358134\nAca-Id:                        009989100700\nTota!-EFT EUR:                       84,78\nÉpargnez avec l'app Q8 pour vos\npleins et achats, T&lBchargez !‘app 08\nou prenez votre carte en magasin\net inscrivez-vous sur sniles.qB.be\nMerci et a bientft !\n%\nke AT\nui\n—\n\n",
 "esso_nav": "T.C, BREVER Sarl\n\nESSO SHOP\n\nRTE DE STAVELOT 7\n\nL-9964 HULDANGE\n\nTEL. 00352/99 85.64.36\n\nesso station@brever .lu\nWe're drivers too.\n\nTICKET CLIENT\nTRANSACTION ACCEPTEE\nDate 25-10-2026 14:15:20\nPomre 2           Super plus\nVo]              10 53: £\nPr             € 1,901/?\nTOTAL            € 20.02\nTVA    17.00 %    € 2591\nNet              2 TI 6 DE\nMASTERCARD            OD\n518272x*xxxxx2608\nNuméro d’ordre PAN    01\nCarte Traité via la puce\nAutorisation    En ligne\n\nCode secret vérifié\nSTAN              982854\n[d, commerc, ****x*x19189\n: Code d'autor .     145748\nAccepté\nAID       A0000000041010\nAC      8527F96488BSF088\nVENTE\nVeuillez garder cette\ncopie\nNuméro station      0125\nNo, ticket    0410520089\n51-651989-83595463\n| _ Merci ét au revoir.\n\n"
}


class LectureTicketNavigateurTests(SimpleTestCase):
    def test_q8_quantite_illisible_montant_par_tableau_tva(self):
        r = analyser_texte(LECTURES_NAVIGATEUR["q8_nav"])
        # litres illisibles (« € Lesb ll ») : montant carburant pris dans le tableau TVA (code E), cigarettes à part
        self.assertEqual((r["prix_total"], r["total_ticket"], r["autres_montant"]), (36.48, 54.78, 18.3))
        self.assertIsNone(r["quantite"])
        self.assertEqual(r["adresse"], "OP D'Schmett 18, 9964 Huldange II")

    def test_esso(self):
        r = analyser_texte(LECTURES_NAVIGATEUR["esso_nav"])
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"], r["pays"]), (10.53, 1.901, 20.02, "LU"))



# Photos binarisées (seuil local) avant lecture, comme le fait désormais le navigateur : lignes carburant lisibles
LECTURES_BINARISEES = {
 "b_q2000": "98 - STATION 4°\nHuldange IT                                                 .\nOP b'Schmett 18\n9964 Huldange IT                            Le                      —\"\nCbj.-No.: 0000305605                         :                     0e\"\nTOI. 00352 - 26908458\n# 08 HULOANGE IT              1123777051                        .\nReco NS, 7148/024/60002 17.04.2026 14:33 -                        4\nFacture       °          Lu                    1e\n*000008 HIQ SUPER+ 98       36,46 EUR Et\n*P:08/1    21,11 | 1,728 EUR/1      +\n025894 LUCKY STRIKE RED 1 18,30 EUR #4\n3 Pe      6,10 EUR/Pc       #\nontant total 5470 ER\nType          Net       TVA       8rut\nÀ: 0,00X     18,30     0,00     18,30\nE:17,00%     31,18      5,30      36,48\nfota!        49,48      5,30      54,78\nVente        DEBIT MASTERCARD contact\\ess                                   À\nXXXXXNXXXKXX 156 1                       Las\n17.11.2026                     14:33:02\nTrm-fd:                        21416879\nAID:                                                           A0006000041010\nTrx, Sea-Wo:                 120220\nTrx. Ref-No:              709473581134\nAta-Id:                     009989100700\nTotal-EFT EUR:                   84,78\nÉpargnez avec l'app 08 pour vos\npleins et achats, T6l8chargez !'app G8\noù prenez votre carte an magasin             p\net inscrivez-vous sur smiles.qB.be        1\nNerci et a bientft !                   ’\n",
 "b_q2600": "08 - STATION UT\nHuldange II                 »                             .\n0P d'Schmett 18                                                ;\n9954 Huldange II                            «                      ve\"\nObj.-No, : 0000306605                                :                          ——\nTel. 00352 - 26908458\n# 06 HULOANGE IT               LU23777051                         ‘\n“Reoù Nu, 744B/021/00002 37.44.2026 14:33 -                         /\nFacture  TE     ;       ‘                    Te\n000008 HIQ SUPER+ 96       36,48 EUR Et\n*P:08/1   21,11 | 1,728 EUR/1     *\n025894 LUCKY STRIKE RED } 18,30 EUR A\n3 Pc     6,10 EUR/Pc      #\nMontant total       54,78 EUR\nTypa            Net        TVA        frut\nÀ: 0,00K     18,30     0,00     18,30\nE:17,00%     31,18      5,30      36,48\nTotal        49,48      5,30      54,78\nVente         DEBIT MASTERCARD contactless                                    à\nXXXXXXXXXXXX 156 1                        ve\n17.11.2026                      14:33:02\nTru-Id:                        21416879\nTotal-EFT EUR:                  SA.78\nÉpargnez avac l'app 08 pour vos\n",
 "b_e2000": "   -        TC, BREVER Sarl   -\nESSO SHOP          :\nPTE DE STAVELOT 7\nL-9964 HULDANGE\nTEL. 00352/99,85.64.36\nesso stationébrever lu\nTICRET CLIENT\nTRANSACTION\" ACCEPTEE\nDate 25-10-2026 14:15:20\n*\nPomre 2       Super plus .\nVol: se        10,53 ?\nPrix   +       € 1,901/?\nTOTAL            £ 20.02\n*   1 0*     ;\nTVA    17.00 %    € 2,91\nNet              € 17,11\nMASTERCARD            Op\n",
 "b_e2600": "‘   ‘    T.C, BREVER Sarl   -\nESSO SHOP          ;\nPTE DE STAVELOT 7\nL-9964 HULDANGE\n            TEL. 00352/99.85.64.36\nesso station@ébrever .lu\nWe're drivers too.\nTICKET CLIENT\nTRANSACTION\" ACCEPTÉE\nDate 25-10-2026 14:15:20\nx\nPompe 2       Super plus .\nVoluse        10.53 ?\nPrix   ,       € 1,901/2\nTOTAL            € 20.02\n+    1 <\nTVA    17.00 %    € 2.91\nNet              € 17,11\nMASTERCARD            OD\n"
}


class LectureTicketBinariseTests(SimpleTestCase):
    def test_q8_litres_lus(self):
        for h in ("b_q2000", "b_q2600"):
            with self.subTest(lecture=h):
                r = analyser_texte(LECTURES_BINARISEES[h])
                self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (21.11, 1.728, 36.48))
                self.assertEqual((r["total_ticket"], r["autres_montant"]), (54.78, 18.3))
                self.assertEqual((r["station"], r["pays"], r["carburant"]), ("Q8", "LU", "ESSENCE98"))

    def test_esso(self):
        for h in ("b_e2000", "b_e2600"):
            with self.subTest(lecture=h):
                r = analyser_texte(LECTURES_BINARISEES[h])
                self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (10.53, 1.901, 20.02))


# Esso Huldange : article « (COL. 2; 32.62 ℓ * € 1.651/ℓ) » sous « *Super plus », tabac et boutique sur le même ticket
LECTURES_ESSO_ARTICLES = {
 "e_art2000": "4 T.C. BREVER Sarl Ë\n“A ESSO SHOP as\nA RTE DE STAVELOT 7 =\n“oy L-9964: HULDANGE >\nA TEL< 00352/99.85.64.36 Be\n4 esso.stationébrever. lu S\neo TICKET CLIENT iE\nLE Approuvé =\n21 ARTICLE TVA MONTANT É\nS224 *Super plus 4 € 53.36 £\nA (COL. 2, 32.62 2¥€ 1.651/£) * :\n24 LUCKY STRIKE 0 € 146.40 £\nA (4,00 * € 36.60)\n7-4 MASCOTTE ORIG HULSEN 4 € 10.20\nes tee\nA TOTAL € 210.485 À\nMastercard € 210.46\n224 MASTERCARD: 534907##k#t1561 OT |\n52 Numéro d'ordre PAN: 00\nZA Carte: Paiement sans contact |\n224 Autorisation: En ligne\n224 Nérification ODCVM propriétaire carte ,\nA STAN: 007156 |\nZA Code d'autor.: 858358\n\n4 ACCEPTÉ\n\n224 Td. commerc. : 4kHKKK 19180\n\nSEA NID: 10000000041010\n\n24 AC: 439A68DE 12088117\n\nSFA VENTE\n\nà Veuillez garder cette copie\n\n24 MASTERCARD\n\neae\nSEA TA type 4 Net Montant TVA\nRS, 4 17.00 € 54,75 € 9,31\nGE 28-11-2026 15:09:56 125 SYUR 0444130109\n.\n",
 "e_art2600": "4 T.C. BREVER Sarl Ë\n=) ESSO SHOP S\n51 RTE DE STAVELOT 7 oS\n“A L-9964- HULDANGE >\nA TEL< 00352/99,65.64.36 os\n4 esso.stat ionébrever. lu 4\na TICKET CLIENT “2\nIE Approuve =\n521 ARTICLE TVA MONTANT «ES\n<2] *Super plus 4 € 53.36 =\nA (COL. 2; 32.62 2 * € 1.651/2) * 2\nx] LUCKY STRIKE 0 € 146.40 |\nZEA (4,00 * € 36.60) £\n54 MASCOTTE ORIG HÜLSEN 4 € 10.20 z\n274 (3.00 * € 3.40) :\nA TOTAL € 210.46 EE\nLE Mastercard € 210.46\nLÀ MASTERCARD: 534997#kktek1561 DT À\n“4 Numéro d'ordre PAN: 00 7\nzee Carte: Paiement sans contact |\nA Autorisation: En ligne :\nze, Nérification ODCVM propriétaire carte\n274 STAN: 007156  !\naes Code d'autor.: 858358\n“4a ACCEPTÉ\n\n224 Td. commerc. : *kHKKE 19180 Ç\nSEA AID: A0000000041010\nPA AC: 439AG8DE 12088117\nESA NENTE\n\n521 Veuillez garder cette copie\n\n2, MASTERCARD\n\neGR WA type _# Net Montant TVA\nGA 4 11.00 € 54,75 € 9,31\nSee) 28-11-2026 18:09:56 125 SYUR 0444130108\naN 13-002709- 18379015\n\nHE Parmer\n"
}


# Même ticket, photo recadrée sur le papier par le navigateur (« ℓ » lu « £ », « 8 » ou « 2 », « * » lu « + »)
LECTURES_ESSO_ARTICLES.update({
 "e_art_nav3200": "{550               Æ\nWe're drivers too.                     £\nT.C. BREVER Sarl                       Z\nESSO SHOP                                  =;\nRTE DE STAVELOT 7                            £\nL-9964 HULDANGE                              5\n TEL+ 00352/99.,85 .64.36                       >\nesso.stationtbrever.Iu      =\nTICKET CLIENT           E\nApprouvé\nARTICLE              TVA       MONTANT     :\n*xSuper plus             4        € 53.36     :\n(COL. 2; 32.62 £ * € 1.651/2) *\nLUCKY STRIKE           0       € 146.40     |\n(4.00 * € 36.60)                             |\n| MASCOTTE ORIG HÜLSEN 4        € 10.20\nÀ (3.00 * € 3.40)\n                            PES\n1 TOTAL            € 210.46\nÀ Mastercard          7           € 210.46\nÀ MASTERCARD:          534997+*++kkk1561 OT\n4 Numéro d'ordre PAN:                   00\n3 Carte:             Paiement sans contact\n4 Autorisation:                   En ligne\n4 Vérification ODCWM propriétaire carte ”\n4 STAN:                            … 007156\n4 Code d'autor.:                +\" 858368\nà Accepté\n4 Id. commerc.:                kebkk19139\nÀ AID:                      A0000000041010\n24 AC:                      439A68DE 12088117     |\nÀ VENTE\n7 Veuillez garder cette copie\nÀ MASTERCARD\nÿ\n4 TVA type           Net Montant TVA\n51     4 17.00      € 54,75       € 9.31\n#\n23 28-11-2026 15:09:56 125 SYUR 0444130109\nÀ 13-002709-18379015\n",
 "e_art_c2600": "               ssc)                   E\nWe're drivers too.                         =\n=\nT.C. BREVER Sarl                        a\nESSQ SHOP                                x\nRTE DE STAVELOT 7                         g\nL-9964 HULDANGE\nTEL< 00352/99.65 64.36                                ;\nesso.stat ion@brever. lu                                 .             =\nTICKET CLIENT      Æ\nApprouvé\nARTICLE             TVA      MONTANT\nxSuper plus            4        € 53.96      :\n(COL. 2; 32.62 8 * € 1.651/L) *          :\nLUCKY STRIKE          0      € 146.40      |\n(4.00 *+ € 36.60)\nMASCOTTE ORIG HÜLSEN 4       € 10,20      (\n(3,00 * € 3.40)\n                            PR\nTOTAL      € 210.46\nMastercard           L            € 210.46\nÀ MASTERCARD:         534997#k+kkkk1561 OT\n4 Numéro d'ordre PAN:                 00\n2 Carte:           Paiement sans contact\n4 Autorisation:                 En ligne\n4 Vérification ODCVM propriétaire carte 7\n4 STAN:                        007156\n3 Code d'autor.:               7 858368\nà hccepté\n4 Id. commerc.:              kkkkrr19139\nÀ AID:                    A0000000041010\nÀ AC:                   439A68DE 12088117     |\nÀ VENTE\nL  Veuillez garder cette copie\n4 MASTERCARD\nÿ\n;A WA type     Net Montant TVA\n      4 17.00      € 54,75       € 9.31\nFA 28-11-2026 15:09:56 125 SYUR 0444130109\nfe -13-002709-18379015\n",
 "e_art_grand": "{£sso)               Æ\nWe're drivers too.                         a\nD TLC. BREVER Sarl                           à\nESSQ SHOP                                    É\nRTE DE STAVELOT 7                            2\nà L-9964 HULDANGE                              È\n| 7EL- 00352/99.85.64.36                       s\n1 esso.stat ionêbrever.lu                .      =\n      TICKET CLIENT          L:\n4                 Approuvé\n4 ARTICLE              TVA      MONTANT     :\n4 +Super plus             4        € 53.36     :\nÀ (COL. 2: 32.62 £ * € 1.651/2) *\n4 LUCKY STRIKE           0       € 146.40     |\n4 (4.00 + € 36.60)                             |\n4  MASCOTTE ORIG HÜLSEN 4        € 10.20     ;\nÀ (3.00 * € 3.40)\n7 nes\n4 TOTAL .        € 210.465\nÀ Mastercard          L           € 210.46\nÀ MASTERCARD:          534907+ktkr 1561 OT\n“4 Numéro d'ordre PAN:                   00\n“2 Carte:             Paiement sans contact\nÆ Autorisation:                   En ligne\n2% Vérification ODCWM propriétaire carte\nZ4 STAN:                         _… 007156\n‘4 Code d'autor.:                +\" 858368\n4 Accepté\n4 Id. commerc.:                kkkkt10139\n£A AID:                      A0000000041010\nZA AC:                      439A68DE 12088117\nÀ VENTE                                    |\nCA Veuillez garder cette copie\n‘À MASTERCARD\nSA TVA type  %           Net Montant TVA\nLA     4 17.00      € 54,75       € 9.31\nMA 28-11-2026 15:09:56 125 SYUR 0444130109\nHA 13-002709-18379015\n"
})


class LectureTicketEssoArticlesTests(SimpleTestCase):
    def test_carburant_seul(self):
        for h, texte in LECTURES_ESSO_ARTICLES.items():
            with self.subTest(lecture=h):
                r = analyser_texte(texte)
                self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"]), (32.62, 1.651, 53.86))
                self.assertEqual((r["total_ticket"], r["carburant"], r["station"], r["pays"], r["date"]),
                                 (210.46, "ESSENCE98", "Esso", "LU", "2026-11-28"))
                self.assertAlmostEqual(r["autres_montant"], 156.6, delta=0.03)


class LectureAfficheurDechetsTests(SimpleTestCase):
    def test_vmin_pas_une_quantite(self):
        r = analyser_texte("EuroSuper95\nL Vmin=5L\nRTE ae 10780 ae Mes")
        self.assertIsNone(r["quantite"])
        self.assertEqual(r["adresse"], "")


class LectureClaudeTests(SimpleTestCase):
    """Lecture par l'API Claude (activée par ANTHROPIC_API_KEY) : l'appel réseau est simulé."""

    def _lire(self, reponse_json, type_plein="fuel"):
        import json
        from unittest import mock
        from . import lecture_ticket
        faux = mock.Mock()
        faux.json.return_value = {"content": [{"type": "text", "text": "```json\n" + json.dumps(reponse_json) + "\n```"}]}
        with mock.patch("requests.post", return_value=faux) as post, \
                mock.patch.object(lecture_ticket, "cle_api", return_value="cle-de-test"):
            res = lecture_ticket.lire_avec_claude(b"image", "image/jpeg", type_plein)
        envoi = post.call_args.kwargs
        self.assertEqual(envoi["headers"]["x-api-key"], "cle-de-test")
        self.assertEqual(envoi["json"]["messages"][0]["content"][0]["type"], "image")
        return res

    def test_afficheur_de_pompe(self):
        r = self._lire({"date": "", "quantite": 7.83, "prix_unitaire": 1.899, "prix_total": 14.87, "total_ticket": None,
                        "adblue": None, "autres_montant": None, "carburant": "ESSENCE98", "station": "",
                        "adresse": "", "pays": "", "texte": "14,87 EUR 7,83 L 1,899 EUR/L SuperPlus98"})
        self.assertEqual((r["quantite"], r["prix_unitaire"], r["prix_total"], r["carburant"], r["moteur"]),
                         (7.83, 1.899, 14.87, "ESSENCE98", "claude"))

    def test_ticket_avec_tabac(self):
        r = self._lire({"date": "2026-11-28", "quantite": 32.62, "prix_unitaire": 1.651, "prix_total": 53.86,
                        "total_ticket": 210.46, "adblue": None, "autres_montant": 156.6, "carburant": "ESSENCE98",
                        "station": "Esso", "adresse": "Rte de Stavelot 7, L-9964 Huldange", "pays": "LU", "texte": "ESSO SHOP"})
        self.assertEqual((r["quantite"], r["prix_total"], r["total_ticket"], r["autres_montant"]), (32.62, 53.86, 210.46, 156.6))
        self.assertEqual((r["station"], r["pays"], r["date"]), ("Esso", "LU", "2026-11-28"))

    def test_quantite_calculee(self):
        r = self._lire({"quantite": None, "prix_unitaire": 1.899, "prix_total": 14.87})
        self.assertEqual(r["quantite"], 7.83)
