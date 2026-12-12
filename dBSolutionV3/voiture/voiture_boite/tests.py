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
