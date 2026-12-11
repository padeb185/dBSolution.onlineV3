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
