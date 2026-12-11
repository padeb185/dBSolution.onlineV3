"""Tests des maintenances externes : factures anciennes (historique) et scan de la facture."""
from datetime import date
from types import SimpleNamespace
from unittest import mock

from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from .forms import MaintenanceExterneForm
from .models import MaintenanceExterne


def _vehicule(**kw):
    valeurs = dict(
        kilometres_chassis=150000, kilometres_moteur=150000, kilometres_boite=150000, kilometres_embrayage=150000,
        kilometres_dernier_entretien=140000, kilometres_remplacement_moteur=0, kilometres_remplacement_boite=0,
        kilometres_remplacement_embrayage=0, date_derniere_intervention=date(2026, 11, 1),
        nombre_remplacements_moteurs=0, nombre_remplacements_boites=0,
    )
    valeurs.update(kw)
    v = SimpleNamespace(**valeurs)
    v.update_kilometres = lambda: None
    v.save = lambda **k: None
    return v


def _appliquer(maintenance, vehicule):
    with mock.patch("voiture.voiture_exemplaire.models.VoitureExemplaire.objects") as objets:
        objets.select_for_update.return_value.get.return_value = vehicule
        maintenance.appliquer_compteurs()
    return vehicule


class FactureAncienneCompteursTests(SimpleTestCase):
    def test_entretien_ancien_ne_fait_pas_reculer_les_compteurs(self):
        m = MaintenanceExterne(type_maintenance="entretien", kilometrage=90000, date_facture=date(2022, 3, 1),
                               historique=True)
        v = _appliquer(m, _vehicule())
        self.assertEqual(v.kilometres_chassis, 150000)
        self.assertEqual(v.kilometres_dernier_entretien, 140000)
        self.assertEqual(v.date_derniere_intervention, date(2026, 11, 1))
        self.assertEqual(m.variation_kilometres, 0)

    def test_entretien_ancien_devient_le_dernier_entretien_connu(self):
        m = MaintenanceExterne(type_maintenance="entretien", kilometrage=120000, date_facture=date(2024, 5, 1),
                               historique=True)
        v = _appliquer(m, _vehicule(kilometres_dernier_entretien=0))
        self.assertEqual(v.kilometres_dernier_entretien, 120000)
        self.assertEqual(v.kilometres_chassis, 150000)

    def test_embrayage_ancien(self):
        m = MaintenanceExterne(type_maintenance="EMBRAYAGE", kilometrage=100000, date_facture=date(2023, 1, 1),
                               historique=True)
        v = _appliquer(m, _vehicule())
        self.assertEqual(v.kilometres_remplacement_embrayage, 100000)
        m2 = MaintenanceExterne(type_maintenance="EMBRAYAGE", kilometrage=60000, date_facture=date(2020, 1, 1),
                                historique=True)
        v2 = _appliquer(m2, _vehicule(kilometres_remplacement_embrayage=100000))
        self.assertEqual(v2.kilometres_remplacement_embrayage, 100000)

    def test_facture_courante_inchangee(self):
        m = MaintenanceExterne(type_maintenance="entretien", kilometrage=152000, date_facture=date(2026, 12, 1))
        v = _appliquer(m, _vehicule())
        self.assertEqual(v.kilometres_chassis, 152000)
        self.assertEqual(v.kilometres_dernier_entretien, 152000)
        self.assertEqual(v.kilometres_rollback, 150000)
        self.assertEqual(m.variation_kilometres, 2000)


class FormulaireFactureAncienneTests(SimpleTestCase):
    def _form(self, cleaned, instance=None):
        form = MaintenanceExterneForm.__new__(MaintenanceExterneForm)
        form.instance = instance or MaintenanceExterne()
        form.cleaned_data = cleaned
        form._errors = {}
        form.add_error = lambda champ, erreur: form._errors.setdefault(champ, []).append(erreur)
        form.fields = {nom: forms.Field(required=False) for nom in ("kilometrage", "date_facture", "facture_fichier")}
        form.changed_data = list(cleaned)   # nouvelle saisie : tous les champs remplis sont modifiés
        return form

    def _clean(self, form):
        with mock.patch.object(forms.ModelForm, "clean", lambda f: f.cleaned_data):
            form.clean()
        return form._errors

    def test_kilometrage_inferieur_accepte_pour_une_facture_ancienne(self):
        vehicule = SimpleNamespace(pk=1, kilometres_chassis=150000)
        erreurs = self._clean(self._form({"voiture_exemplaire": vehicule, "kilometrage": 80000,
                                          "historique": True, "date_facture": date(2021, 6, 1)}))
        self.assertEqual(erreurs, {})

    def test_kilometrage_facultatif_pour_une_facture_ancienne_seulement(self):
        vehicule = SimpleNamespace(pk=1, kilometres_chassis=150000)
        self.assertEqual(self._clean(self._form({"voiture_exemplaire": vehicule, "kilometrage": None,
                                                 "historique": True, "date_facture": date(2021, 6, 1)})), {})
        self.assertIn("kilometrage", self._clean(self._form({"voiture_exemplaire": vehicule, "kilometrage": None,
                                                             "historique": False, "date_facture": date(2026, 6, 1)})))

    def test_kilometrage_inferieur_refuse_pour_une_facture_courante(self):
        vehicule = SimpleNamespace(pk=1, kilometres_chassis=150000)
        erreurs = self._clean(self._form({"voiture_exemplaire": vehicule, "kilometrage": 80000,
                                          "historique": False, "date_facture": date(2026, 6, 1)}))
        self.assertIn("kilometrage", erreurs)

    def test_facture_ancienne_pas_dans_le_futur(self):
        erreurs = self._clean(self._form({"voiture_exemplaire": None, "kilometrage": None,
                                          "historique": True, "date_facture": date(2099, 1, 1)}))
        self.assertIn("date_facture", erreurs)

    def test_fichier_facture(self):
        ok = SimpleUploadedFile("f.pdf", b"%PDF-1.4 test", content_type="application/pdf")
        self.assertIs(self._form({"facture_fichier": ok}).clean_facture_fichier(), ok)
        png = SimpleUploadedFile("f.png", b"\x89PNG\r\n\x1a\nxxxx", content_type="image/png")
        self.assertIs(self._form({"facture_fichier": png}).clean_facture_fichier(), png)
        for nom, contenu in (("f.pdf", b"pas un pdf"), ("f.exe", b"MZ"), ("f.jpg", b"%PDF-")):
            with self.assertRaises(forms.ValidationError):
                self._form({"facture_fichier": SimpleUploadedFile(nom, contenu)}).clean_facture_fichier()
