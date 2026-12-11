from django.test import TestCase

# Create your tests here.


from django.test import SimpleTestCase as _SimpleTestCase


class ArborescenceModelesTests(_SimpleTestCase):
    def test_production(self):
        from .arborescence import production
        self.assertEqual(production(3, 2019, 12, 2023), "03/2019 → 12/2023")
        self.assertTrue(production(9, 2024, None, None).startswith("09/2024 → "))
        self.assertEqual(production(None, None, None, None), "—")
        self.assertEqual(production(None, 2019, None, 2023), "2019 → 2023")

    def test_lien_autoscout(self):
        from .arborescence import lien_autoscout
        self.assertEqual(lien_autoscout("Porsche", "911"), "https://www.autoscout24.be/fr/lst/porsche/911?cy=B")
        self.assertEqual(lien_autoscout("Mercedes-Benz", "Classe C"),
                         "https://www.autoscout24.be/fr/lst/mercedes-benz/classe-c?cy=B")

    def test_liens_autoscout_pays(self):
        from .autoscout import liens_autoscout
        de = liens_autoscout("BMW", "M3", pays="DE", annee_debut=2014, annee_fin=2020)
        self.assertEqual([l["url"] for l in de], [
            "https://www.autoscout24.de/lst/bmw/m3?cy=D&fregfrom=2014&fregto=2020",
            "https://www.autoscout24.com/lst/bmw/m3?cy=D,A,B,E,F,I,L,NL&fregfrom=2014&fregto=2020"])
        # Pays européen sans site AutoScout24 : Europe seulement
        self.assertEqual(len(liens_autoscout("Audi", "A4", pays="GB")), 1)
        self.assertIn("autoscout24.com", liens_autoscout("Audi", "A4", pays="GB")[0]["url"])
        # Hors Europe : autoscout24.com sans filtre de pays
        self.assertEqual(liens_autoscout("Ford", "Mustang", pays="US")[0]["url"], "https://www.autoscout24.com/lst/ford/mustang")
