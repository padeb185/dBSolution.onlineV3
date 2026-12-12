from django.test import SimpleTestCase, TestCase


class PitLaneTests(SimpleTestCase):
    """Plan de la pit lane : ordre des box selon la numérotation, sens de circulation selon le circuit."""

    def _trackday(self, **kw):
        import datetime
        from .models import Trackday
        return Trackday(circuit=Trackday._meta.get_field("circuit").choices[0][0], date_debut=datetime.date(2026, 5, 1),
                        nombre_box=4, **kw)

    def test_ordre_et_sens(self):
        from types import SimpleNamespace
        from unittest import mock
        from .models import BoxPitLane, Trackday
        t = self._trackday(pit_numerotation="bas_haut", sens_circuit="anti_horaire")
        box = BoxPitLane(trackday=t, pit_lane=1, numero=3, team="Team A", societe="Société A")
        with mock.patch.object(Trackday, "boxes_occupes", return_value={(1, 1): ["loc"]}), \
                mock.patch.object(Trackday, "boxes_pit_lane", new=SimpleNamespace(all=lambda: [box])):
            lignes = t.pit_lane_plan()[0]["lignes"]
        self.assertEqual([l["numero"] for l in lignes], [4, 3, 2, 1])
        self.assertEqual(lignes[1]["occupant"].team, "Team A")
        self.assertEqual(lignes[3]["locations"], ["loc"])
        self.assertFalse(t.voitures_descendent)
        self.assertTrue(self._trackday(sens_circuit="horaire").voitures_descendent)


class RetourMaterielTests(SimpleTestCase):
    """Récupération du matériel prêté : manquant / endommagé → dommage retenu sur la caution."""

    def _appel(self, etat, montant=None):
        from decimal import Decimal
        from unittest import mock
        from . import views_caution as v
        from .models import DommageLocation, Location, LocationOption
        loc = Location()
        opt = LocationOption(location=loc, type_option="camera", quantite=2, valeur_remplacement=Decimal("150"))
        with mock.patch.object(LocationOption, "save", lambda self, **k: None), \
                mock.patch.object(DommageLocation, "save", lambda self, **k: None), \
                mock.patch.object(DommageLocation.objects, "filter", return_value=mock.Mock(first=lambda: None)):
            return opt, v.enregistrer_retour_materiel(loc, opt, etat, None, montant=montant)

    def test_manquant_valeur_remplacement(self):
        from decimal import Decimal
        opt, d = self._appel("MANQUANT")
        self.assertFalse(opt.rendu)
        self.assertEqual(d.montant_pieces, Decimal("300.00"))
        self.assertEqual(d.categorie, "MATERIEL")

    def test_endommage_et_ok(self):
        from decimal import Decimal
        opt, d = self._appel("ENDOMMAGE", Decimal("40"))
        self.assertTrue(opt.rendu)
        self.assertEqual(d.total_tvac, Decimal("40.00"))
        opt, d = self._appel("OK")
        self.assertIsNone(d)
        self.assertTrue(opt.rendu)


class RecettesTrackdayTests(SimpleTestCase):
    """Statistiques Trackday : recettes par type (camembert 3D)."""

    def test_recettes_detail(self):
        from decimal import Decimal
        from types import SimpleNamespace
        from unittest import mock
        from .models import Trackday
        loc = SimpleNamespace(taux_tva=Decimal("21"), prix_vehicule_htva=Decimal("1000.00"),
                              total_boxes_tvac=Decimal("121.00"), total_options_tvac=Decimal("60.50"),
                              total_instructeur_htva=Decimal("200.00"), total_deuxieme_pilote_htva=Decimal("0"),
                              total_carburant_htva=Decimal("50.00"), total_km_supplementaires_htva=Decimal("0"))
        with mock.patch.object(Trackday, "locations_liste", lambda self: [loc, loc]):
            r = Trackday().recettes_detail()
        self.assertEqual(r["vehicule"], Decimal("2000.00"))
        self.assertEqual(r["box"], Decimal("200.00"))
        self.assertEqual(r["materiel"], Decimal("100.00"))
        self.assertEqual(r["carburant"], Decimal("100.00"))
        self.assertEqual(list(r)[0], "vehicule")
