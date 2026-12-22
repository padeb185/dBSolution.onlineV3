from decimal import Decimal as D

from django.test import SimpleTestCase

from core.simulateur_achat import amortissement, devaluation, entretien, synthese


class SimulateurAchatTests(SimpleTestCase):
    """Calculs du simulateur d'achat (dévaluation, entretien et freins, amortissement, coût au km)."""

    def test_devaluation_marque(self):
        renault = devaluation(30000, "Renault", "essence", 0, 15000, 5)
        porsche = devaluation(30000, "Porsche", "essence", 0, 15000, 5)
        self.assertEqual(renault["marque_etude"], "RENAULT")
        self.assertEqual(len(renault["lignes"]), 5)
        self.assertGreater(porsche["valeur_finale"], renault["valeur_finale"])      # décote plus lente
        valeurs = [l["valeur"] for l in renault["lignes"]]
        self.assertEqual(valeurs, sorted(valeurs, reverse=True))
        self.assertEqual(sum(l["perte"] for l in renault["lignes"]), D("30000") - renault["valeur_finale"])

    def test_devaluation_kilometrage_et_plafond(self):
        peu = devaluation(30000, "Renault", "essence", 0, 5000, 5)
        beaucoup = devaluation(30000, "Renault", "essence", 0, 40000, 5)
        self.assertGreater(peu["valeur_finale"], beaucoup["valeur_finale"])
        occasion = devaluation(90000, "Porsche", "essence", 3, 5000, 4)            # jamais au-dessus du prix payé
        self.assertTrue(all(l["valeur"] <= D("90000") for l in occasion["lignes"]))

    def test_entretien_coefficient_de_gamme(self):
        bmw = entretien("BMW", "diesel", 0, 30000, 5)
        dacia = entretien("Dacia", "diesel", 0, 30000, 5)
        self.assertEqual((bmw["gamme"], bmw["coefficient"]), ("premium", D("1.5")))
        self.assertEqual(dacia["coefficient"], D("0.7"))
        nombres = {l["code"]: l["nombre"] for l in bmw["lignes"]}
        self.assertEqual(nombres, {"petit_entretien": 5, "gros_entretien": 5, "freins_avant": 2,
                                   "freins_arriere": 1, "courroie": 1, "pneus": 3})
        self.assertEqual(bmw["total"], D("10950.00"))
        self.assertEqual(bmw["total_freins"], D("1050.00"))                         # (250 × 2 + 200) × 1,5
        self.assertEqual(bmw["par_km"], D("0.073"))

    def test_entretien_electrique_et_occasion(self):
        e = entretien("Dacia", "electrique", 45000, 8000, 3)
        codes = [l["code"] for l in e["lignes"]]
        self.assertNotIn("courroie", codes)
        self.assertEqual(e["km_fin"], 69000)
        self.assertEqual({l["code"]: l["nombre"] for l in e["lignes"]}["freins_avant"], 1)   # 60 000 km franchis
        self.assertNotIn("courroie", [l["code"] for l in entretien("Renault", "essence", courroie=False)["lignes"]])

    def test_intervalles_des_freins(self):
        defaut = {l["code"]: l for l in entretien("Renault", "essence", 0, 40000, 6)["lignes"]}      # 240 000 km
        self.assertEqual((defaut["freins_avant"]["intervalle_km"], defaut["freins_avant"]["nombre"]), (60000, 4))
        self.assertEqual((defaut["freins_arriere"]["intervalle_km"], defaut["freins_arriere"]["nombre"]), (80000, 3))
        impose = {l["code"]: l for l in entretien("Renault", "essence", 0, 40000, 6, freins_avant_km=40000,
                                                  freins_arriere_km=120000)["lignes"]}
        self.assertEqual((impose["freins_avant"]["nombre"], impose["freins_arriere"]["nombre"]), (6, 2))

    def test_amortissement_lineaire(self):
        a = amortissement(10000, 3, [D("8000"), D("6500")])
        self.assertEqual([l["dotation"] for l in a["lignes"]], [D("3333.33"), D("3333.33"), D("3333.34")])
        self.assertEqual(a["lignes"][-1]["vnc"], D("0.00"))
        self.assertEqual(a["lignes"][0]["ecart"], D("8000") - D("6666.67"))
        self.assertIsNone(a["lignes"][2]["marche"])
        long = amortissement(10000, 2, [D("8000"), D("6000"), D("5000")])           # détention > amortissement
        self.assertEqual(len(long["lignes"]), 3)
        self.assertEqual(long["lignes"][2]["dotation"], D("0.00"))
        self.assertEqual(long["lignes"][2]["ecart"], D("5000.00"))

    def test_synthese_au_km(self):
        s = synthese([{"montant": D("15000")}, {"montant": D("5000")}], 0, 5, 15000)
        self.assertEqual(s["cout_net"], D("20000.00"))
        self.assertEqual(s["par_km"], D("0.267"))
        self.assertEqual(s["par_mois"], D("333.33"))
        self.assertEqual(s["postes"][0]["part_pct"], D("75.00"))
