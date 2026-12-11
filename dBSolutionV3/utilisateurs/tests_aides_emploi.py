"""Aides à l'emploi : premiers engagements (fédéral), Job Plus et travailleurs âgés (Wallonie)."""
from datetime import date
from decimal import Decimal as D
from unittest import mock

from django.test import SimpleTestCase

from . import aides_emploi_belgique as A


class PremiersEngagementsTests(SimpleTestCase):
    def test_premier_travailleur(self):
        self.assertEqual(A.premiers_engagements(1, date(2024, 1, 1), date(2026, 12, 1))[0], D("2000"))
        self.assertEqual(A.premiers_engagements(1, date(2024, 1, 1), date(2026, 3, 1))[0], D("3100"))

    def test_suivants_nouveau_regime_12_trimestres(self):
        self.assertEqual(A.premiers_engagements(4, date(2026, 9, 1), date(2026, 12, 1), D("0.8"))[0], D("800.00"))
        self.assertEqual(A.premiers_engagements(2, date(2026, 7, 1), date(2029, 6, 1))[0], D("1000.00"))
        self.assertEqual(A.premiers_engagements(2, date(2026, 7, 1), date(2029, 7, 1))[0], D("0"))

    def test_transitoire(self):
        # 2e travailleur engagé au T1 2025 : 5 × 1.550, 4 × 1.050, 4 × 450
        self.assertEqual(A.premiers_engagements(2, date(2025, 1, 15), date(2026, 6, 1))[0], D("1050.00"))
        self.assertEqual(A.premiers_engagements(3, date(2025, 1, 15), date(2027, 6, 1))[0], D("450.00"))
        self.assertEqual(A.premiers_engagements(4, date(2025, 1, 15), date(2026, 9, 1))[0], D("0"))


class JobPlusTests(SimpleTestCase):
    def test_durees(self):
        self.assertEqual(A.duree_job_plus("4", 23, "cess"), 12)
        self.assertEqual(A.duree_job_plus("4", 23, "cesi"), 24)
        self.assertEqual(A.duree_job_plus("4", 40, "aucun"), 0)
        self.assertEqual(A.duree_job_plus("12", 40, "superieur"), 12)
        self.assertEqual(A.duree_job_plus("12", 58, "superieur"), 24)
        self.assertEqual(A.duree_job_plus("24", 30, "cesi"), 36)
        self.assertEqual(A.duree_job_plus("aptitude", 30, ""), 36)

    def test_montants(self):
        jp = A.job_plus("12", date(2026, 9, 1), date(2026, 12, 1), date(1980, 1, 1), "superieur", True, D("1"))
        self.assertEqual(jp["mensuel"], D("1200.00"))
        self.assertEqual(jp["fin"], date(2027, 9, 1))
        jp = A.job_plus("12", date(2026, 9, 1), date(2026, 12, 1), date(1980, 1, 1), "superieur", False, D("0.6"))
        self.assertEqual(jp["mensuel"], D("600.00"))
        self.assertEqual(A.job_plus("12", date(2026, 9, 1), date(2026, 12, 1), None, "", False, D("0.4"))["alerte"], "mi_temps")
        self.assertEqual(A.job_plus("12", date(2026, 3, 1), date(2026, 12, 1))["alerte"], "avant_reforme")
        self.assertEqual(A.job_plus("12", date(2026, 9, 1), date(2027, 9, 1))["alerte"], "hors_periode")


class TravailleursAgesTests(SimpleTestCase):
    def test_tranches_et_plafond(self):
        self.assertEqual(A.travailleurs_ages(date(1969, 12, 31), date(2026, 12, 1), 3500, 1, True)[0], D("400.00"))
        self.assertEqual(A.travailleurs_ages(date(1966, 11, 15), date(2026, 12, 1), 3500, 1, True)[0], D("1000.00"))
        self.assertEqual(A.travailleurs_ages(date(1960, 1, 1), date(2026, 12, 1), 3500, 1, True)[0], D("1500.00"))
        self.assertEqual(A.travailleurs_ages(date(1966, 1, 1), date(2026, 12, 1), 4600, 1, True)[0], D("0"))
        self.assertEqual(A.travailleurs_ages(date(1966, 1, 1), date(2026, 12, 1), 3500, 1, False)[0], D("0"))
        self.assertEqual(A.travailleurs_ages(date(1966, 1, 1), date(2030, 1, 1), 3500, 1, True)[0], D("0"))

    def test_non_cumul_et_manuel(self):
        a = A.calculer_aides(date(2026, 12, 1), 1, 3000, date(1960, 1, 1), pe_rang=2, pe_debut=date(2026, 10, 1),
                             ages_active=True)
        self.assertEqual(a["reduction_groupe_cible"], D("500.00"))     # 1.500 €/trim. > 1.000 €
        self.assertTrue(a["source_rgc"].startswith("ages"))
        a = A.calculer_aides(date(2026, 12, 1), pe_rang=1, pe_debut=date(2026, 1, 1), reduction_manuelle=D("50"))
        self.assertEqual((a["reduction_groupe_cible"], a["source_rgc"]), (D("50.00"), "manuelle"))


class PaieAvecAidesTests(SimpleTestCase):
    def test_paie_job_plus_et_premier_travailleur(self):
        from .models import PaieUtilisateur, Utilisateur
        u = Utilisateur(pk=1, nom="X", prenom="Y", date_naissance=date(1990, 5, 1))
        p = PaieUtilisateur(utilisateur=u, mois=12, annee=2026, salaire_brut_mensuel=D("2800"),
                            statut_travailleur="employe", regime_travail=D("100"),
                            date_entree_service=date(2026, 9, 1), premiers_engagements_rang=1,
                            job_plus_porte="12", job_plus_diplome="superieur", entreprise_moins_20_etp=True)
        with mock.patch.object(PaieUtilisateur, "pays_paie", "BE"), \
                mock.patch.object(PaieUtilisateur, "est_paie_nationale", False), \
                mock.patch.object(PaieUtilisateur, "jours_conges_pris_annee", lambda self: D("0")):
            sans = PaieUtilisateur(utilisateur=u, mois=12, annee=2026, salaire_brut_mensuel=D("2800"),
                                   statut_travailleur="employe", regime_travail=D("100"))
            r0 = sans.calculer()
            r = p.calculer()
            self.assertEqual(p.aide_job_plus, D("1200.00"))
            self.assertEqual(p.reduction_groupe_cible_appliquee, min(D("666.67"), r0["cotisations_patronales_nettes"]))
            self.assertLess(p.salaire_total, sans.salaire_total)
            self.assertEqual(p.cout_net_apres_aides, p.salaire_total - D("1200.00"))
            self.assertEqual(p.salaire_net_mois, sans.salaire_net_mois)   # aucun effet sur le net du travailleur
            self.assertIn("Premiers", str(p.reduction_groupe_cible_libelle))
