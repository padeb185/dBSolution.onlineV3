from django.test import TestCase

# Create your tests here.



from django.test import SimpleTestCase


class PairesBoiteMoteurTests(SimpleTestCase):
    """Liens boîte ↔ moteur déduits des modèles (voiture_boite/liens.py)."""

    def test_paires(self):
        from voiture.voiture_boite.liens import paires_boite_moteur
        boites = [("B1", "M1"), ("B2", "M1"), ("B1", "M2"), ("B3", "M9")]
        moteurs = [("E1", "M1"), ("E2", "M2"), ("E3", "M3")]
        self.assertEqual(paires_boite_moteur(boites, moteurs), {("B1", "E1"), ("B2", "E1"), ("B1", "E2")})


class ReferencesBoitesTests(SimpleTestCase):
    """Références réelles substituées aux boîtes génériques (data/references.py)."""

    def test_regles(self):
        from voiture.voiture_boite.data.references import raffiner
        golf = {"modele": "Golf", "generation": "Mk7"}
        self.assertEqual(raffiner("Volkswagen", golf, [{"couple_nm": 200}], "DSG 7 rapports (DQ200)", 2014),
                         ("Volkswagen", "DSG DQ200"))
        # DQ200 limitée à 250 Nm
        self.assertEqual(raffiner("Volkswagen", golf, [{"couple_nm": 320}], "DSG 7 rapports (DQ200)", 2012),
                         ("Volkswagen", "DSG DQ250"))
        # AL4 : 210 Nm maximum
        self.assertIsNone(raffiner("Peugeot", {"modele": "407"}, [{"couple_nm": 370}], "AL4 4 rapports", 2008))
        self.assertEqual(raffiner("Peugeot", {"modele": "206"}, [{"couple_nm": 147}], "AL4 4 rapports", 2003),
                         ("PSA / Renault", "AL4 (DPO)"))
        # 7G-DCT : Mercedes transversales seulement
        self.assertIsNone(raffiner("Mercedes-Benz", {"modele": "Classe S", "generation": "W222"}, [],
                                   "7G-DCT 7 rapports", 2014))
        self.assertEqual(raffiner("Mercedes-Benz", {"modele": "CLA", "generation": "C117"}, [],
                                  "7G-DCT 7 rapports", 2016), ("Mercedes-Benz", "7G-DCT (724.0)"))
        # BMW traction (Active Tourer) : non traité
        self.assertIsNone(raffiner("BMW", {"modele": "Série 2 Active Tourer", "generation": "F45"}, [],
                                   "Steptronic 8 rapports", 2015))
        self.assertEqual(raffiner("BMW", {"modele": "Série 3", "generation": "F30"}, [{"couple_nm": 400}],
                                  "Steptronic 8 rapports", 2013), ("ZF", "8HP"))


    def test_regles_lot2(self):
        from voiture.voiture_boite.data.references import raffiner
        mini = {"modele": "Cooper", "generation": "R56"}
        self.assertEqual(raffiner("Mini", mini, [{"couple_nm": 240, "nombre_cylindres": 4}], "Steptronic 6 rapports", 2009),
                         ("Aisin", "GA6F21 (6 rapports)"))
        f56 = {"modele": "Cooper", "generation": "F56"}
        self.assertEqual(raffiner("Mini", f56, [{"couple_nm": 220, "nombre_cylindres": 3}], "Steptronic 8 rapports", 2019),
                         ("Getrag", "7DCT300"))
        self.assertEqual(raffiner("Mini", f56, [{"couple_nm": 330, "nombre_cylindres": 4}], "Steptronic 8 rapports", 2019),
                         ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)"))
        volvo = {"modele": "V70 / XC70", "generation": "P3"}
        self.assertIsNone(raffiner("Volvo", volvo, [{"couple_nm": 185, "nombre_cylindres": 4}], "Geartronic 6 rapports", 2007))
        self.assertEqual(raffiner("Volvo", volvo, [{"couple_nm": 400, "nombre_cylindres": 5}], "Geartronic 6 rapports", 2011),
                         ("Aisin", "TF-80SC (6 rapports)"))
        self.assertEqual(raffiner("Land Rover", {"modele": "Discovery Sport", "generation": "L550"},
                                  [{"couple_nm": 430, "nombre_cylindres": 4}], "BVA 8 rapports", 2016), ("ZF", "9HP"))


    def test_regles_lot3(self):
        from voiture.voiture_boite.data.references import raffiner
        self.assertEqual(raffiner("Alfa Romeo", {"modele": "Giulietta"}, [{"couple_nm": 250}], "TCT 6 rapports", 2014),
                         ("FPT", "C635 DDCT (TCT)"))
        self.assertEqual(raffiner("Nissan", {"modele": "Qashqai", "generation": "J11"},
                                  [{"couple_nm": 190, "carburant": "ESS"}], "CVT", 2017), ("Jatco", "CVT8 JF016E"))
        self.assertIsNone(raffiner("Toyota", {"modele": "Auris"}, [{"couple_nm": 300, "cylindree_l": 2.0,
                                                                     "carburant": "DIE"}], "CVT", 2009))


    def test_regles_manuelles(self):
        from voiture.voiture_boite.data.references import raffiner
        self.assertEqual(raffiner("Peugeot", {"modele": "206"}, [{"couple_nm": 147, "cylindree_l": 1.6}],
                                  "BVM 5 rapports", 2003), ("PSA", "MA/5"))
        self.assertEqual(raffiner("Citroën", {"modele": "Berlingo"}, [{"couple_nm": 215, "cylindree_l": 1.6}],
                                  "BVM 5 rapports", 2006), ("PSA", "BE4/5"))
        self.assertEqual(raffiner("Renault", {"modele": "Clio"}, [{"couple_nm": 145, "cylindree_l": 1.2}],
                                  "BVM 5 rapports", 2006), ("Renault", "JH3"))


    def test_regles_lot5(self):
        from voiture.voiture_boite.data.references import raffiner
        golf = {"modele": "Golf", "generation": "", "variante": "1.6 TDI"}
        self.assertEqual(raffiner("Volkswagen", golf, [{"couple_nm": 250}], "BVM 5 rapports", 2010),
                         ("Volkswagen", "MQ250 (02R / 02S)"))
        self.assertEqual(raffiner("Volkswagen", golf, [{"couple_nm": 350}], "BVM 6 rapports", 2014),
                         ("Volkswagen", "MQ350 (02M / 02Q)"))
        self.assertIsNone(raffiner("Volkswagen", golf, [{"couple_nm": 150}], "BVM 5 rapports", 1992))
        gc = {"modele": "Grand Cherokee", "variante": "5.7 V8"}
        self.assertEqual(raffiner("Jeep", gc, [{"couple_nm": 529, "nombre_cylindres": 8}], "BVA 8 rapports", 2014),
                         ("Chrysler", "TorqueFlite 8 (8HP70)"))
        ch = {"modele": "Charger", "variante": "3.6 V6"}
        self.assertEqual(raffiner("Dodge", ch, [{"couple_nm": 359, "nombre_cylindres": 6}], "BVA 8 rapports", 2015),
                         ("Chrysler", "TorqueFlite 8 (8HP45 / 845RE)"))


    def test_regles_lot6(self):
        from voiture.voiture_boite.data.references import raffiner
        tg = {"modele": "Touareg", "generation": "7L", "variante": "3.0 TDI"}
        self.assertEqual(raffiner("Volkswagen", tg, [{"couple_nm": 500}], "Tiptronic 6 rapports", 2007),
                         ("Aisin", "TR-60SN (09D)"))
        cy = {"modele": "Cayenne", "generation": "92A", "variante": "Cayenne S"}
        self.assertEqual(raffiner("Porsche", cy, [{"couple_nm": 500}], "Tiptronic S 6 rapports", 2010),
                         ("Aisin", "TR-80SD (0C8)"))
        corsa = {"modele": "Corsa", "generation": "Corsa C", "variante": "1.2"}
        self.assertEqual(raffiner("Opel", corsa, [{"couple_nm": 110, "cylindree_l": 1.2}], "BVM 5 rapports", 2001),
                         ("Opel", "F13"))
        astra = {"modele": "Astra", "generation": "Astra J", "variante": "1.7 CDTI"}
        self.assertEqual(raffiner("Opel", astra, [{"couple_nm": 280, "cylindree_l": 1.7}], "BVM 6 rapports", 2010),
                         ("Opel", "M32"))


    def test_regles_lot7(self):
        from voiture.voiture_boite.data.references import raffiner
        fi = {"modele": "Fiesta", "generation": "Mk6", "variante": "1.25"}
        self.assertEqual(raffiner("Ford", fi, [{"couple_nm": 114, "cylindree_l": 1.25}], "BVM 5 rapports", 2008),
                         ("Ford", "IB5"))
        mo = {"modele": "Mondeo", "generation": "CD391", "variante": "2.0 TDCi"}
        self.assertEqual(raffiner("Ford", mo, [{"couple_nm": 340, "cylindree_l": 2.0, "carburant": "DSL"}],
                                  "BVM 6 rapports", 2014), ("Ford", "MMT6"))
        jz = {"modele": "Jazz", "generation": "GD", "variante": "1.2"}
        self.assertEqual(raffiner("Honda", jz, [{"couple_nm": 110, "cylindree_l": 1.2, "carburant": "ESS"}], "CVT",
                                  2002), ("Honda", "CVT SWRA"))


    def test_regles_lot8(self):
        from voiture.voiture_boite.data.references import raffiner
        e90 = {"modele": "Série 3", "generation": "E90", "variante": "320d"}
        self.assertEqual(raffiner("BMW", e90, [{"couple_nm": 350}], "BVM 6 rapports", 2007), ("ZF", "S6-37 (GS6-37)"))
        self.assertEqual(raffiner("BMW", e90, [{"couple_nm": 400}], "BVM 6 rapports", 2007), ("ZF", "S6-53 (GS6-53)"))
        vx = {"modele": "Astra", "generation": "Astra Mk5 (H)", "variante": "1.9 CDTi"}
        self.assertEqual(raffiner("Vauxhall", vx, [{"couple_nm": 280, "cylindree_l": 1.9}], "BVM 6 rapports", 2005),
                         ("Opel", "M32"))


    def test_regles_lot9(self):
        from voiture.voiture_boite.data.references import raffiner
        p208 = {"modele": "208", "generation": "P21", "variante": "1.2 PureTech 100"}
        self.assertEqual(raffiner("Peugeot", p208, [{"couple_nm": 205, "cylindree_l": 1.2, "carburant": "ESS"}],
                                  "BVM 6 rapports", 2019), ("PSA", "MB6"))
        self.assertIsNone(raffiner("Peugeot", p208, [{"couple_nm": 250, "cylindree_l": 1.5, "carburant": "DSL"}],
                                   "BVM 6 rapports", 2019))


    def test_regles_lot10(self):
        from voiture.voiture_boite.data.references import raffiner
        meg = {"modele": "Mégane", "generation": "Z", "variante": "1.5 dCi 110"}
        self.assertEqual(raffiner("Renault", meg, [{"couple_nm": 240, "cylindree_l": 1.5}], "BVM 6 rapports", 2010),
                         ("Renault", "TL4"))
        self.assertEqual(raffiner("Renault", meg, [{"couple_nm": 320, "cylindree_l": 1.9}], "BVM 6 rapports", 2010),
                         ("Renault", "ND4"))
        c = {"modele": "Classe C", "generation": "W203", "variante": "C 220 CDI"}
        self.assertEqual(raffiner("Mercedes-Benz", c, [{"couple_nm": 340}], "BVM 6 rapports", 2004),
                         ("Mercedes-Benz", "716.6"))


    def test_regles_lot11(self):
        from voiture.voiture_boite.data.references import raffiner
        i30 = {"modele": "i30", "generation": "PD", "variante": "1.0 T-GDi"}
        self.assertEqual(raffiner("Hyundai", i30, [{"couple_nm": 242, "cylindree_l": 1.4}], "BVM 6 rapports", 2018),
                         ("Hyundai", "M6CF3 / M6CF4"))
        self.assertEqual(raffiner("Hyundai", i30, [{"couple_nm": 137, "cylindree_l": 1.4}], "BVM 6 rapports", 2018),
                         ("Hyundai", "M6CF1"))
        sp = {"modele": "Sportage", "generation": "QL", "variante": "2.0 CRDi"}
        self.assertEqual(raffiner("Kia", sp, [{"couple_nm": 400, "cylindree_l": 2.0}], "BVM 6 rapports", 2016),
                         ("Hyundai", "M6GF2"))


    def test_regles_lot12(self):
        from voiture.voiture_boite.data.references import raffiner
        gp = {"modele": "Grande Punto", "generation": "199", "variante": "1.3 Multijet"}
        self.assertEqual(raffiner("Fiat", gp, [{"couple_nm": 200, "cylindree_l": 1.3}], "BVM 5 rapports", 2006),
                         ("FPT", "C510"))
        g = {"modele": "Giulietta", "generation": "940", "variante": "2.0 JTDm"}
        self.assertEqual(raffiner("Alfa Romeo", g, [{"couple_nm": 350, "cylindree_l": 2.0}], "BVM 6 rapports", 2012),
                         ("FPT", "C635"))
        a = {"modele": "159", "generation": "939", "variante": "1.9 JTDm"}
        self.assertEqual(raffiner("Alfa Romeo", a, [{"couple_nm": 320, "cylindree_l": 1.9}], "BVM 6 rapports", 2006),
                         ("Opel", "M32 (C544)"))


    def test_regles_lot13(self):
        from voiture.voiture_boite.data.references import raffiner
        st = {"modele": "Focus", "generation": "C307", "variante": "ST 2.5"}
        self.assertEqual(raffiner("Ford", st, [{"couple_nm": 320, "cylindree_l": 2.5, "carburant": "ESS"}],
                                  "BVM 6 rapports", 2005), ("Ford", "M66"))
        v = {"modele": "XC60", "generation": "P3", "variante": "D5"}
        self.assertEqual(raffiner("Volvo", v, [{"couple_nm": 420, "cylindree_l": 2.4, "carburant": "DSL"}],
                                  "BVM 6 rapports", 2010), ("Ford", "M66"))


    def test_regles_lot16(self):
        from voiture.voiture_boite.data.references import raffiner
        c = {"modele": "Clio", "generation": "B/C/S", "variante": "1.6 16v"}
        self.assertEqual(raffiner("Renault", c, [{"couple_nm": 151, "cylindree_l": 1.6}], "BVA 4 rapports", 2001),
                         ("PSA / Renault", "AL4 (DPO)"))
        self.assertIsNone(raffiner("Renault", c, [{"couple_nm": 300, "cylindree_l": 3.0}], "BVA 4 rapports", 2001))


    def test_regles_mini(self):
        from voiture.voiture_boite.data.references import raffiner
        r56 = {"modele": "Cooper", "generation": "R56", "variante": "Cooper S 1.6 175"}
        self.assertEqual(raffiner("Mini", r56, [{"couple_nm": 240, "carburant": "ESS"}], "BVM 6 rapports", 2007),
                         ("Getrag", "GS6-53BG"))
        f56 = {"modele": "Cooper", "generation": "F56", "variante": "Cooper 1.5 136"}
        self.assertEqual(raffiner("Mini", f56, [{"couple_nm": 220, "carburant": "ESS"}], "BVM 6 rapports", 2014),
                         ("Getrag", "GS6-59SG"))


    def test_regles_lot17(self):
        from voiture.voiture_boite.data.references import raffiner
        f = {"modele": "F-150", "generation": "P415", "variante": "5.0 V8"}
        self.assertEqual(raffiner("Ford USA", f, [{"couple_nm": 515, "nombre_cylindres": 8}], "BVA 6 rapports", 2011),
                         ("Ford", "6R80"))
        a = {"modele": "Astra", "generation": "Astra J", "variante": "1.4 Turbo"}
        self.assertEqual(raffiner("Opel", a, [{"couple_nm": 200}], "BVA 6 rapports", 2010), ("GM", "6T40"))


    def test_regles_lot18(self):
        from voiture.voiture_boite.data.references import raffiner
        i30 = {"modele": "i30", "generation": "FD", "variante": "1.4"}
        self.assertEqual(raffiner("Hyundai", i30, [{"couple_nm": 137, "cylindree_l": 1.4, "carburant": "ESS"}],
                                  "BVA 6 rapports", 2007), ("Hyundai", "A4CF1"))
        sp = {"modele": "Sportage", "generation": "SL", "variante": "2.0 CRDi"}
        self.assertEqual(raffiner("Kia", sp, [{"couple_nm": 383, "cylindree_l": 2.0, "carburant": "DSL"}],
                                  "BVA 6 rapports", 2010), ("Hyundai", "A6LF2"))


    def test_regles_lot19(self):
        from voiture.voiture_boite.data.references import raffiner
        a4 = {"modele": "A4", "generation": "B8", "variante": "2.0 TDI"}
        self.assertEqual(raffiner("Audi", a4, [{"couple_nm": 380}], "S tronic 7 rapports", 2012),
                         ("Audi", "S tronic DL501 (0B5)"))
        a3 = {"modele": "A3", "generation": "8V", "variante": "1.4 TFSI"}
        self.assertEqual(raffiner("Audi", a3, [{"couple_nm": 250}], "S tronic 7 rapports", 2013),
                         ("Volkswagen", "DSG DQ200"))
        b6 = {"modele": "A4", "generation": "B6", "variante": "2.0"}
        self.assertEqual(raffiner("Audi", b6, [{"couple_nm": 195}], "CVT Multitronic", 2001), ("Audi", "Multitronic 01J"))


    def test_regles_pdk(self):
        from voiture.voiture_boite.data.references import raffiner
        c = {"modele": "911", "generation": "997", "variante": "Carrera S"}
        self.assertEqual(raffiner("Porsche", c, [{"couple_nm": 420}], "PDK Gen1", 2009), ("ZF", "7DT45 (PDK)"))
        self.assertEqual(raffiner("Porsche", c, [{"couple_nm": 700}], "PDK Gen1", 2010), ("ZF", "7DT70 (PDK)"))


    def test_regles_lot20(self):
        from voiture.voiture_boite.data.references import raffiner
        g = {"modele": "Golf", "generation": "Mk4", "variante": "1.6"}
        self.assertEqual(raffiner("Volkswagen", g, [{"couple_nm": 145, "cylindree_l": 1.6}], "BVA 4 rapports", 1998),
                         ("Volkswagen", "01M"))
        up = {"modele": "up!", "generation": "AA", "variante": "1.0 60"}
        self.assertEqual(raffiner("Volkswagen", up, [{"couple_nm": 95, "cylindree_l": 1.0}], "BVM 5 rapports", 2012),
                         ("Volkswagen", "MQ100"))


    def test_regles_lot21(self):
        from voiture.voiture_boite.data.references import raffiner
        y = {"modele": "Yaris", "generation": "XP130", "variante": "1.33"}
        self.assertEqual(raffiner("Toyota", y, [{"couple_nm": 125, "cylindree_l": 1.33, "carburant": "ESS"}], "CVT",
                                  2012), ("Toyota", "CVT K411"))
        c = {"modele": "Corolla", "generation": "E120", "variante": "1.6"}
        self.assertEqual(raffiner("Toyota", c, [{"couple_nm": 150, "cylindree_l": 1.6, "carburant": "ESS"}], "CVT",
                                  2003), ("Aisin", "U341E"))


    def test_regles_lot22(self):
        from voiture.voiture_boite.data.references import raffiner
        r = {"modele": "Renegade", "generation": "BU", "variante": "1.4 MultiAir"}
        self.assertEqual(raffiner("Jeep", r, [{"couple_nm": 250, "carburant": "ESS"}], "BVA 10 rapports", 2018),
                         ("ZF", "9HP"))
        w = {"modele": "Wrangler", "generation": "JL", "variante": "3.6 V6"}
        self.assertEqual(raffiner("Jeep", w, [{"couple_nm": 353, "carburant": "ESS", "nombre_cylindres": 6,
                                                "type_moteur": "ATM"}], "BVA 10 rapports", 2018),
                         ("Chrysler", "TorqueFlite 8 (850RE)"))


    def test_regles_mazda(self):
        from voiture.voiture_boite.data.references import raffiner
        cx5 = {"modele": "Mazda CX-5", "generation": "KE", "variante": "2.2 Skyactiv-D"}
        self.assertEqual(raffiner("Mazda", cx5, [{"couple_nm": 420, "cylindree_l": 2.2, "carburant": "DSL"}],
                                  "BVA 6 rapports", 2012), ("Mazda", "GW6A-EL (Skyactiv-Drive)"))
        self.assertEqual(raffiner("Mazda", cx5, [{"couple_nm": 210, "cylindree_l": 2.0, "carburant": "ESS"}],
                                  "BVA 6 rapports", 2012), ("Mazda", "FW6A-EL (Skyactiv-Drive)"))


    def test_regles_lot24(self):
        from voiture.voiture_boite.data.references import raffiner
        c = {"modele": "Camry", "generation": "XV40", "variante": "3.5 V6"}
        self.assertEqual(raffiner("Toyota USA", c, [{"couple_nm": 336, "cylindree_l": 3.5, "carburant": "ESS"}],
                                  "BVA 6 rapports", 2006), ("Aisin", "U660E"))
        h = {"modele": "Hilux", "generation": "AN10", "variante": "3.0 D-4D"}
        self.assertEqual(raffiner("Toyota", h, [{"couple_nm": 343, "cylindree_l": 3.0, "carburant": "DSL"}],
                                  "BVA 6 rapports", 2005), ("Aisin", "A750E / A750F"))


    def test_regles_lot27(self):
        from voiture.voiture_boite.data.references import raffiner
        t = {"modele": "Traverse", "generation": "C1XX", "variante": "3.6 V6"}
        self.assertEqual(raffiner("Chevrolet", t, [{"couple_nm": 361, "nombre_cylindres": 6}], "BVA 10 rapports", 2018),
                         ("GM", "9T65"))

    def test_regles_lot29(self):
        from voiture.voiture_boite.data.references import raffiner
        from voiture.voiture_boite.data.boites_auto import boites_de
        t8 = {"modele": "XC90", "generation": "SPA", "variante": "T8 Recharge 455"}
        hyb = [{"couple_nm": 400, "type_moteur": "HYB_E", "carburant": "ESS"}]
        self.assertEqual(raffiner("Volvo", t8, hyb, "BVA 8 rapports", 2022), ("Aisin", "TG-81SD (AWF8G55)"))
        b5 = dict(t8, variante="B5 250")
        self.assertEqual(raffiner("Volvo", b5, hyb, "BVA 8 rapports", 2020), ("Aisin", "AWF8F35 / AWF8F45 (8 rapports)"))
        lignes = [d for d in __import__("voiture.voiture_modele.data.modeles", fromlist=["MODELES"]).MODELES["Volvo"]
                  if d.get("generation") == "CMA" and "T5 Recharge" in str(d.get("variante"))]
        for d in lignes:
            self.assertEqual([n for _, n in boites_de("Volvo", d)], ["DCT 7 rapports"])
