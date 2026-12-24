from decimal import Decimal

from django.test import SimpleTestCase

from investissements.simulation_calcul import chiffres_cles, extraire_parametres, nom_par_defaut, requete


class SimulationCalculTests(SimpleTestCase):
    SIM = {"rapport": {"a_payer_achat": 6200.456, "budget_mensuel": Decimal("812.3")},
           "cout_km": {"par_mois": Decimal("540.126"), "par_km": Decimal("0.43219")},
           "devaluation": {"valeur_retenue": Decimal("14500")},
           "hypotheses": {"prix": Decimal("32000"), "annees": Decimal("5"), "km_an": 15000},
           "pret": {"mensualite": Decimal("489.999")}}

    def test_parametres_non_vides_et_champs_connus(self):
        donnees = {"marque": "BMW", "prix": "32000", "co2": "", "courroie": "on", "calculer": "1", "pirate": "x"}
        p = extraire_parametres(donnees, ["marque", "prix", "co2", "courroie", "apport"])
        self.assertEqual(p, {"marque": "BMW", "prix": "32000", "courroie": "on"})

    def test_requete_rouvre_et_recalcule(self):
        q = requete({"marque": "Alfa Romeo", "prix": "32000"}, simulation=7)
        self.assertEqual(q, "marque=Alfa+Romeo&prix=32000&calculer=1&simulation=7")

    def test_chiffres_cles(self):
        c = chiffres_cles(self.SIM)
        self.assertEqual(c["a_payer_achat"], Decimal("6200.46"))
        self.assertEqual(c["mensualite"], Decimal("490.00"))
        self.assertEqual(c["cout_km"], Decimal("0.432"))
        self.assertEqual((c["annees"], c["km_an"]), (5, 15000))

    def test_sans_pret_et_nom_par_defaut(self):
        c = chiffres_cles({**self.SIM, "pret": None})
        self.assertIsNone(c["mensualite"])
        self.assertEqual(nom_par_defaut("BMW Série 3", c), "BMW Série 3 – 32 000 – 5 ans")
