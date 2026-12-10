from django.test import TestCase

# Create your tests here.


from decimal import Decimal as _D
from django.test import SimpleTestCase as _SimpleTestCase


class EstimationCourroieTests(_SimpleTestCase):
    """Estimation du prix d'un remplacement par constructeur (calculs, sans base de données)."""

    def _l(self, id, marque, modele_id, moteur_id, pieces, minutes, taux=50):
        mo = (_D(minutes) / 60 * _D(taux)).quantize(_D("0.01"))
        return {"id": id, "marque": marque, "modele_id": modele_id, "modele": f"M{modele_id}",
                "moteur_id": moteur_id, "moteur": f"E{moteur_id}", "pieces": _D(pieces), "minutes": minutes,
                "main_oeuvre": mo, "taux": _D(taux), "total": _D(pieces) + mo, "date": None}

    def test_statistiques(self):
        from .estimation import statistiques
        s = statistiques([self._l(1, "VW", 1, 1, "200", 180), self._l(2, "VW", 1, 1, "300", 240)], _D("60"), 21)
        self.assertEqual(s["pieces"], _D("250.00"))
        self.assertEqual(s["minutes"], 210)
        self.assertEqual(s["main_oeuvre"], _D("210.00"))
        self.assertEqual(s["htva"], _D("460.00"))
        self.assertEqual(s["tvac"], _D("556.60"))
        self.assertEqual(s["fiabilite"], "faible")

    def test_par_constructeur_et_vehicule(self):
        from types import SimpleNamespace as NS
        from .estimation import par_constructeur, pour_vehicule
        lignes = [self._l(1, "VW", 1, 1, "200", 180), self._l(2, "Audi", 2, 2, "400", 300),
                  self._l(3, "VW", 3, 3, "250", 200)]
        res = par_constructeur(lignes, _D("50"), 21)
        self.assertEqual(res[0]["marque"], "VW")
        self.assertEqual(res[0]["stats"]["nombre"], 2)
        ex = NS(voiture_modele=NS(pk=9, voiture_marque=NS(nom_marque="VW")), voiture_moteur=None)
        self.assertEqual(pour_vehicule(lignes, ex, _D("50"), 21)["base"], "marque")
        ex = NS(voiture_modele=NS(pk=9, voiture_marque=NS(nom_marque="BMW")), voiture_moteur=NS(pk=2))
        self.assertEqual(pour_vehicule(lignes, ex, _D("50"), 21)["base"], "moteur")
        ex = NS(voiture_modele=NS(pk=9, voiture_marque=NS(nom_marque="BMW")), voiture_moteur=None)
        self.assertEqual(pour_vehicule(lignes, ex, _D("50"), 21)["base"], "atelier")
        self.assertIsNone(pour_vehicule([], ex, _D("50"), 21))
