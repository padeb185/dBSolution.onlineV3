from django.test import SimpleTestCase

from core.plaques_speciales import ROSE, ROUGE, VERT_MOUSSE, plaque_speciale


class PlaquesSpecialesTests(SimpleTestCase):
    def _type(self, pays, numero):
        s = plaque_speciale(pays, numero)
        return s and s["type"]

    def test_belgique(self):
        self.assertEqual(self._type("Belgique", "Z-ABC-123"), "be_marchand")
        self.assertEqual(self._type("BE", "y-abc-123"), "be_essai")
        self.assertEqual(self._type("Belgique", "V-ABC-123"), "be_professionnelle")
        self.assertEqual(self._type("Belgique", "U-AAB-001"), "be_nationale")
        self.assertEqual(self._type("Belgique", "ZZA-123"), "be_essai")          # avant 2021
        self.assertEqual(self._type("Belgique", "1-ZAB-123"), "be_marchand")     # avant 2021, avec index
        self.assertEqual(plaque_speciale("Belgique", "Z-ABC-123")["texte"], VERT_MOUSSE)
        self.assertEqual(plaque_speciale("Belgique", "Z-ABC-123")["fond"], "#FFFFFF")

    def test_belgique_plaques_ordinaires(self):
        for numero in ("1-ABC-123", "2-VAB-123", "1-YAB-123", "ABC-123", "O-ABC-123", "TX-AAA-123"):
            self.assertIsNone(plaque_speciale("Belgique", numero), numero)

    def test_france(self):
        self.assertEqual(self._type("France", "W-123-AB"), "fr_w_garage")
        self.assertEqual(self._type("FR", "WW-123-AB"), "fr_ww")
        self.assertEqual(plaque_speciale("France", "W-123-AB")["fond"], ROSE)
        self.assertIsNone(plaque_speciale("France", "WA-123-AB"))
        self.assertIsNone(plaque_speciale("France", "AB-123-CD"))

    def test_allemagne(self):
        self.assertEqual(self._type("Allemagne", "B 06123"), "de_professionnel")
        self.assertEqual(self._type("DE", "M-07 1234"), "de_collection")
        self.assertEqual(self._type("Allemagne", "HH 05123"), "de_controle")
        self.assertEqual(plaque_speciale("Allemagne", "B 06123")["texte"], ROUGE)
        courte = plaque_speciale("Allemagne", "K 04123")
        self.assertEqual(courte["type"], "de_courte_duree")
        self.assertTrue(courte["sans_euro"])
        self.assertEqual(self._type("Allemagne", "HH 1234 A"), "de_exportation")
        for numero in ("B AB 1234", "M X 6", "HH AB 603", "HAB123E", "HH-1234", "H-AB 123E"):
            self.assertIsNone(plaque_speciale("Allemagne", numero), numero)

    def test_autres_pays_europeens(self):
        cas = {("Pays-Bas", "HA-12-34"): "nl_marchand", ("Pays-Bas", "FH-12-34"): "nl_marchand",
               ("Royaume-Uni", "12345"): "gb_trade", ("Pologne", "W 123456"): "pl_essai",
               ("Slovaquie", "BA-M 123"): "sk_marchand", ("Slovaquie", "BA-MA123"): "sk_marchand",
               ("Bulgarie", "123 B 456"): "bg_marchand", ("Finlande", "A-599"): "fi_essai",
               ("Roumanie", "B 123 PROBE"): "ro_essai", ("RO", "CJ 101 PROBE"): "ro_essai"}
        for (pays, numero), attendu in cas.items():
            self.assertEqual(self._type(pays, numero), attendu, numero)
        ordinaires = (("Pays-Bas", "AB-12-34"), ("Pays-Bas", "12-HA-34"), ("Royaume-Uni", "AB12 CDE"),
                      ("Royaume-Uni", "A 1234"), ("Pologne", "WA 12345"), ("Slovaquie", "BA-123AB"),
                      ("Bulgarie", "CA 1234 AB"), ("Finlande", "ABC-123"), ("Roumanie", "B 123 ABC"))
        for pays, numero in ordinaires:
            self.assertIsNone(plaque_speciale(pays, numero), numero)
        self.assertEqual(plaque_speciale("Bulgarie", "123 B 456")["bande_droite"], ROUGE)

    def test_autres_pays_et_vide(self):
        self.assertIsNone(plaque_speciale("Luxembourg", "1234"))
        self.assertIsNone(plaque_speciale("Italie", "Z-ABC-123"))
        self.assertIsNone(plaque_speciale("Belgique", ""))
        self.assertIsNone(plaque_speciale(None, None))
