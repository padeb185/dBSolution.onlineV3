"""Catalogue des plateformes et régression de la synthèse fiscale avec véhicules."""
from datetime import date
from decimal import Decimal
from types import SimpleNamespace
from unittest import mock

from django.test import SimpleTestCase

from vtc import fiscalite
from vtc.plateformes_catalogue import CATALOGUE, proposees, type_de


class Catalogue(SimpleTestCase):
    def test_pays(self):
        be, autres = proposees("BE", [])
        self.assertEqual(be[:2], ["Uber", "Bolt"])
        self.assertIn("B Taxis", be)
        self.assertNotIn("LeCab", be)
        self.assertIn("LeCab", autres)
        fr, _a = proposees("FR", [])
        self.assertIn("Heetch", fr)
        self.assertIn("G7", fr)

    def test_deja_enregistrees(self):
        be, _a = proposees("BE", ["uber", "BOLT"])
        self.assertNotIn("Uber", be)
        self.assertNotIn("Bolt", be)

    def test_noms_uniques_et_types(self):
        noms = [n.lower() for n, _t, _p in CATALOGUE]
        self.assertEqual(len(noms), len(set(noms)))
        self.assertEqual(type_de("g7"), "CENTRALE")
        self.assertEqual(type_de("Inconnue"), "PLATEFORME")


class SyntheseAvecVehicule(SimpleTestCase):
    """Régression : le financement du véhicule écrasait la date de fin de période (`fin`)."""

    def test_fin_reste_une_date(self):
        ex = SimpleNamespace(pk=1)
        v = SimpleNamespace(pk=1, voiture_exemplaire=ex, date_debut=None, date_fin=None)
        rel = [SimpleNamespace(date_debut=date(2025, 3, 1), date_fin=date(2025, 3, 31), km=1000, vehicule_id=1,
                               tva=None)]
        fi = {"mode": "credit", "libelle": "Crédit", "organisme": "", "loyers": Decimal("0"),
              "interets": Decimal("120"), "sans_amortissement": False, "objet": None}
        tot = {"nb_courses": 50, "km": 1000, "montant_brut": Decimal("2000"), "commission": Decimal("500"),
               "net": Decimal("1500"), "revenu_societe": Decimal("1500")}
        with mock.patch.object(fiscalite, "energie_periode", return_value=(Decimal("100"), Decimal("21"))), \
                mock.patch.object(fiscalite, "entretien_periode", return_value=Decimal("50")), \
                mock.patch.object(fiscalite, "annuels_annee", return_value=Decimal("30")), \
                mock.patch.object(fiscalite, "financement_annee", return_value=fi), \
                mock.patch.object(fiscalite, "amortissement_annuel", return_value=(Decimal("0"), Decimal("0"), None)), \
                mock.patch("vtc.calculs.totaux", return_value=tot):
            s = fiscalite.synthese_annee(None, "BE", None, [v], rel, 2025, aujourdhui=date(2026, 12, 13))
        self.assertEqual(s["fin"], date(2025, 12, 31))
        self.assertEqual(s["jours_calendrier"], 306)       # du 1er mars au 31 décembre 2025
        self.assertEqual(s["financement"], Decimal("120.00"))
        self.assertEqual(s["par_vehicule"][0]["financement"], fi)
        fiscalite.tableau_periodes(s, [s])


class SaisieCoursesPlateformes(SimpleTestCase):
    """La liste des plateformes de la saisie des courses est peuplée avec le catalogue."""

    def _form(self, enregistrees=(), data=None):
        from vtc.forms import ReleveForm
        objs = [SimpleNamespace(pk=7, nom=n) for n in enregistrees]
        with mock.patch("vtc.forms.PlateformeVTC.objects") as m, \
                mock.patch("core.pays.pays_societe", return_value="BE"):
            m.filter.return_value.filter.return_value = objs
            m.filter.return_value.values_list.return_value = list(enregistrees)
            m.filter.return_value.first.return_value = None
            form = ReleveForm(data=data, societe=None)
            return form, m

    def test_liste_peuplee(self):
        form, _m = self._form(["Uber"])
        groupes = dict((g, c) for g, c in form.fields["plateforme"].choices if isinstance(c, list))
        valeurs = [v for c in groupes.values() for v, _l in c]
        self.assertIn("7", valeurs)                       # plateforme enregistrée
        self.assertIn("cat:Bolt", valeurs)                # catalogue du pays
        self.assertIn("cat:B Taxis", valeurs)
        self.assertIn("__direct__", valeurs)
        self.assertNotIn("cat:Uber", valeurs)             # déjà enregistrée
        self.assertIn("cat:LeCab", valeurs)               # autres plateformes

    def test_catalogue_cree_a_l_enregistrement(self):
        form, m = self._form()
        form.cleaned_data = {"plateforme": "cat:bolt"}
        with mock.patch("vtc.forms.PlateformeVTC.objects") as m2:
            m2.filter.return_value.first.return_value = None
            p = form.clean_plateforme()
        self.assertIsNone(p.pk)
        self.assertEqual(p.nom, "Bolt")
        form.cleaned_data = {"plateforme": "inconnue"}
        with mock.patch("vtc.forms.PlateformeVTC.objects") as m2:
            m2.filter.return_value.first.return_value = None
            from django import forms as djf
            with self.assertRaises(djf.ValidationError):
                form.clean_plateforme()
