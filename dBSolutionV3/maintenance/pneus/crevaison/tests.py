from django.test import TestCase

# Create your tests here.


from types import SimpleNamespace
from unittest import mock

from django.test import SimpleTestCase


class PneuRemplacementTests(SimpleTestCase):
    """Crevaison : remplacement par le pneu monté ou par un autre pneu (manufacturier → gamme, taille, indices)."""

    def _pneu(self, pk=1, fab="MICHELIN", nom="Pilot Sport 5", l="225", h="45", j="17", c="94", v="Y", oem=""):
        return SimpleNamespace(pk=pk, manufacturier=fab, nom_type=nom, pneus_largeur=l, pneus_hauteur=h, pneus_jante=j,
                               indice_charge=c, indice_vitesse=v, numero_oem=oem,
                               get_type_pneus_display=lambda: "Été", get_manufacturier_display=lambda: fab.title())

    def test_dimension_et_libelle(self):
        from .forms import dimension_pneu, essieu_de_la_roue, libelle_pneu
        self.assertEqual(dimension_pneu(self._pneu()), "225/45 R17 94Y")
        self.assertEqual(dimension_pneu(self._pneu(l="245", h="35", j="20", c="95", v="ZR Y")), "245/35 ZR20 95Y")
        self.assertEqual(libelle_pneu(self._pneu(oem="AO")), "Pilot Sport 5 – 225/45 R17 94Y (AO)")
        self.assertEqual((essieu_de_la_roue("AVG"), essieu_de_la_roue("ARD"), essieu_de_la_roue("SECOURS")),
                         ("avant", "arriere", None))

    def _clean(self, donnees, montes):
        from django import forms as djforms
        from maintenance.obligatoires import ChampsObligatoiresMaintenanceMixin
        from .forms import CrevaisonForm
        form = CrevaisonForm.__new__(CrevaisonForm)
        form.cleaned_data = dict(donnees)
        form.pneus_montes = montes
        form.instance = SimpleNamespace()
        erreurs = []
        form.add_error = lambda champ, msg: erreurs.append(champ)
        with mock.patch.object(djforms.ModelForm, "clean", lambda self: self.cleaned_data), \
                mock.patch.object(ChampsObligatoiresMaintenanceMixin, "clean", lambda self: self.cleaned_data, create=True):
            cleaned = form.clean()
        return cleaned, erreurs

    def test_meme_pneu_repris_du_train_monte(self):
        monte = self._pneu()
        cleaned, erreurs = self._clean({"solution": "REMPLACEMENT_1", "roue": "AVD", "choix_pneu": "MEME"},
                                       {"avant": monte, "arriere": None})
        self.assertEqual(erreurs, [])
        self.assertIs(cleaned["pneu_nouveau"], monte)
        self.assertEqual((cleaned["pneu_fabricant"], cleaned["pneu_dimension"]), ("MICHELIN", "225/45 R17 94Y"))
        _c, erreurs = self._clean({"solution": "REMPLACEMENT_1", "roue": "ARG", "choix_pneu": "MEME"},
                                  {"avant": monte, "arriere": None})
        self.assertEqual(erreurs, ["choix_pneu"])                  # aucun pneu monté à l'arrière

    def test_autre_pneu(self):
        autre = self._pneu(pk=2, fab="PIRELLI", nom="P Zero (PZ4)", c="97", v="ZR Y", l="255", h="35", j="19")
        cleaned, erreurs = self._clean({"solution": "REMPLACEMENT_2", "roue": "AVG", "choix_pneu": "AUTRE",
                                        "pneu_fabricant": "CHOISIR", "pneu_nouveau": autre, "pneu_dimension": ""},
                                       {"avant": None, "arriere": None})
        self.assertEqual(erreurs, [])
        self.assertEqual((cleaned["pneu_fabricant"], cleaned["pneu_dimension"]), ("PIRELLI", "255/35 ZR19 97Y"))
        _c, erreurs = self._clean({"solution": "REMPLACEMENT_1", "roue": "AVG", "choix_pneu": "AUTRE",
                                   "pneu_fabricant": "CHOISIR", "pneu_nouveau": None, "pneu_dimension": ""},
                                  {"avant": None, "arriere": None})
        self.assertEqual(erreurs, ["pneu_fabricant"])

    def test_reparation_inchangee(self):
        cleaned, erreurs = self._clean({"solution": "REPARATION", "roue": "AVG"}, {"avant": None, "arriere": None})
        self.assertEqual((erreurs, "pneu_nouveau" in cleaned), ([], False))
