from django.test import TestCase

# Create your tests here.


from django.test import SimpleTestCase


class EmbrayagesBoitesAutoTests(SimpleTestCase):
    """Élément de démarrage des boîtes automatiques et des CVT (embrayages_auto)."""

    def _e(self, fab, nom, annee=2015, couple=300, marque="BMW"):
        from voiture.voiture_embrayage.data.embrayages_auto import embrayage_pour
        return embrayage_pour(marque, nom, annee, couple, False, 200, fab)

    def test_reference_automatique_sans_embrayage_a_sec(self):
        e = self._e("ZF", "8HP")
        self.assertIn("Convertisseur de couple", e["nom_du_type"])
        self.assertEqual(e["type_lubrification"], "BAIN_HUILE")
        self.assertEqual(e["volant_moteur"], "AUTOMATIQUE")

    def test_mini_r50_cvt_zf_vt1f(self):
        e = self._e("ZF", "VT1F (CVT)", 2004, 150, "Mini")
        self.assertEqual(e["nom_du_type"], "Embrayages multidisques à bain d'huile (ZF VT1F)")
        self.assertEqual(e["type_embrayage"], "MULTIDISQUE")
        self.assertIn("MiniMania", e["remarques"])

    def test_cvt_sources(self):
        self.assertIn("Convertisseur", self._e("Jatco", "CVT8 JF016E")["nom_du_type"])
        self.assertIn("Convertisseur", self._e("Honda", "CVT SE5A")["nom_du_type"])
        self.assertIn("multidisques", self._e("Honda", "CVT SWRA")["nom_du_type"])
        self.assertIn("à préciser", self._e("Mini", "CVT")["nom_du_type"])

    def test_double_embrayage_d_apres_la_fiche(self):
        self.assertEqual(self._e("Getrag", "6DCT250 (EDC6 / DC4 / DPS6)")["type_lubrification"], "SEC")
        self.assertEqual(self._e("Getrag", "7DCT300")["type_lubrification"], "BAIN_HUILE")
        self.assertEqual(self._e("ZF", "7DT45 (PDK)")["type_lubrification"], "BAIN_HUILE")

    def test_anciennes_et_generiques(self):
        self.assertEqual(self._e(None, "Hydra-Matic 4 rapports", 1950)["nom_du_type"],
                         "Coupleur hydraulique (boîte automatique)")
        self.assertEqual(self._e(None, "BVA 3 rapports", 1975)["nom_du_type"], "Convertisseur de couple (boîte automatique)")
        self.assertIsNone(self._e(None, "e-CVT"))
        self.assertIn("Mono-disque", self._e(None, "BVM 6 rapports")["nom_du_type"])

    def test_mini_r50_boite(self):
        from voiture.voiture_boite.data.boites_auto import boites_de
        from voiture.voiture_modele.data.modeles import MODELES
        r50 = [d for d in MODELES["Mini"] if d.get("generation") == "R50" and "Cooper 1.6" in (d.get("variante") or "")]
        self.assertTrue(r50)
        self.assertIn(("ZF", "VT1F (CVT)"), boites_de("Mini", r50[0]))
        r52s = [d for d in MODELES["Mini"] if d.get("generation") == "R52" and "Cooper S" in (d.get("variante") or "")]
        for d in r52s:
            self.assertNotIn(("ZF", "VT1F (CVT)"), boites_de("Mini", d))
