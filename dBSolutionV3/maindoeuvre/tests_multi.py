"""Mode multi-mécaniciens : lecture des lignes postées, répartition du temps, du facturé et du coût."""
import uuid
from decimal import Decimal as D
from unittest import mock

from django.http import QueryDict
from django.test import SimpleTestCase

from . import multi
from .models import IntervenantMainDoeuvre, MainDoeuvre


def _post(**valeurs):
    q = QueryDict(mutable=True)
    for k, v in valeurs.items():
        q[k.replace("__", "-")] = v
    return q


class LecturePostTests(SimpleTestCase):
    def test_absent(self):
        self.assertIsNone(multi.lire_post(_post(temps_heures="1")))

    def test_lignes(self):
        a, b = uuid.uuid4(), uuid.uuid4()
        post = _post(**{"multi_mec__actif": "1",
                        "multi_mec__0__utilisateur": str(a), "multi_mec__0__heures": "1", "multi_mec__0__minutes": "30",
                        "multi_mec__0__role": "principal",
                        "multi_mec__1__utilisateur": str(b), "multi_mec__1__heures": "0", "multi_mec__1__minutes": "45",
                        "multi_mec__1__role": "inconnu",
                        "multi_mec__2__utilisateur": str(uuid.uuid4()), "multi_mec__2__heures": "0"})   # sans temps
        with mock.patch("utilisateurs.models.Utilisateur.objects") as objets:
            objets.filter.return_value.filter.return_value.values_list.return_value = [a, b]
            d = multi.lire_post(post, societe_id=1)
        self.assertTrue(d["actif"])
        self.assertEqual([(l["minutes"], l["role"]) for l in d["lignes"]], [(90, "principal"), (45, "aide")])

    def test_desactive(self):
        d = multi.lire_post(_post(**{"multi_mec__actif": "0", "multi_mec__0__utilisateur": "x"}))
        self.assertEqual(d, {"actif": False, "lignes": [], "applique": False})


class RepartitionTests(SimpleTestCase):
    def _fiche(self):
        mo = MainDoeuvre(temps_minutes=120, taux_horaire=D("60"))
        i1 = IntervenantMainDoeuvre(main_oeuvre=mo, utilisateur_id=uuid.uuid4(), temps_minutes=90, role="principal")
        i2 = IntervenantMainDoeuvre(main_oeuvre=mo, utilisateur_id=uuid.uuid4(), temps_minutes=30, role="apprenti")
        i1._taux_cache, i2._taux_cache = D("40"), D("20")
        mo._intervenants_cache = [i1, i2]
        mo.pk = uuid.uuid4()
        return mo, i1, i2

    def test_parts_et_couts(self):
        mo, i1, i2 = self._fiche()
        self.assertTrue(mo.multi_mecaniciens)
        self.assertEqual(mo.cout_total, D("120.00"))
        parts = mo.parts()
        self.assertEqual([p["facture"] for p in parts], [D("90.00"), D("30.00")])
        self.assertEqual(mo.cout_interne, D("70.00"))          # 1,5 h × 40 + 0,5 h × 20
        self.assertEqual(mo.temps_travaille_display, "2h00")

    def test_parts_statistiques(self):
        from .statistiques import parts_main_oeuvre
        mo, i1, i2 = self._fiche()
        seul = parts_main_oeuvre([mo], i2.utilisateur_id)
        self.assertEqual((seul[0].temps_minutes, seul[0].cout_total, seul[0].cout_interne), (30, D("30.00"), D("10.00")))
        self.assertEqual(len(parts_main_oeuvre([mo])), 2)
