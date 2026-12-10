"""
Tests des moteurs de paie nationaux (sans base de données) :
    python manage.py test utilisateurs.tests_paie_pays
"""
from datetime import date
from decimal import Decimal as D

from django.test import SimpleTestCase

from . import paie_etats_unis as US
from . import paie_france as FR
from . import paie_royaume_uni as GB
from .paie_pays import echeance, moteur, regles_paie


def equilibre(lignes):
    return sum(l["debit"] for l in lignes) == sum(l["credit"] for l in lignes)


class PaieFranceTests(SimpleTestCase):
    def test_non_cadre_2500(self):
        r = FR.calculer_paie(D("2500"))
        # cotisations salariales ~ 21 % (vieillesse, AGIRC-ARRCO T1, CEG, CSG / CRDS)
        self.assertEqual(r["onss"], D("521.01"))
        self.assertEqual(r["net_avant_impot"], D("1978.99"))
        self.assertEqual(r["imposable"], D("2050.22"))
        self.assertEqual(r["taux_precompte"], D("2.90"))     # grille du taux neutre
        self.assertTrue(r["taux_pas_neutre"])
        self.assertGreater(r["reduction_generale"], 0)       # RGDU sous 3 SMIC

    def test_taux_personnalise(self):
        r = FR.calculer_paie(D("2500"), taux_pas=D("7.5"))
        self.assertEqual(r["precompte"], (r["imposable"] * D("0.075")).quantize(D("0.01")))
        self.assertFalse(r["taux_pas_neutre"])

    def test_rgdu_maximale_au_smic_et_nulle_a_3_smic(self):
        self.assertEqual(FR.coefficient_rgdu(FR.SMIC_MENSUEL_RGDU, D("1"), "moins_11"), D("0.3973"))
        self.assertEqual(FR.coefficient_rgdu(FR.SMIC_MENSUEL_RGDU * 3, D("1"), "moins_11"), D("0"))
        self.assertEqual(FR.coefficient_rgdu(FR.SMIC_MENSUEL_RGDU, D("1"), "50_et_plus"), D("0.4013"))

    def test_cadre_tranche_2(self):
        r = FR.calculer_paie(D("5000"), cadre=True)
        codes = {l["code"] for l in r["lignes_cotisations"]}
        self.assertTrue({"agirc_t2", "ceg_t2", "cet", "apec", "prevoyance_cadre"} <= codes)

    def test_dirigeant_sans_chomage(self):
        r = FR.calculer_paie(D("4000"), statut="dirigeant")
        codes = {l["code"] for l in r["lignes_cotisations"]}
        self.assertNotIn("chomage", codes)
        self.assertNotIn("ags", codes)
        self.assertEqual(r["reduction_generale"], 0)

    def test_grille_taux_neutre(self):
        self.assertEqual(FR.taux_neutre(D("1634.99")), D("0"))
        self.assertEqual(FR.taux_neutre(D("2500")), D("5.3"))
        self.assertEqual(FR.taux_neutre(D("60000")), D("43"))

    def test_ecritures_equilibrees(self):
        for brut in (D("1823.03"), D("3200"), D("9000")):
            r = FR.calculer_paie(brut, cadre=True, mutuelle_salarie=D("35"), mutuelle_employeur=D("35"),
                                 heures_sup=D("10"), taux_horaire=D("15"))
            lignes = FR.ecritures_paie("employe", r["brut"], r["par_organisme"], r["precompte"], r["net"],
                                       date_paiement=date(2026, 12, 31))
            self.assertTrue(equilibre(lignes), brut)


class PaieRoyaumeUniTests(SimpleTestCase):
    def test_1257l_2500(self):
        r = GB.calculer_paie(D("2500"), pension_salarie=0, pension_employeur=0)
        self.assertEqual(r["precompte"], D("290.20"))        # (2 500 – 12 579 / 12 = 1 451) × 20 %
        self.assertEqual(r["ni_salarie"], D("116.16"))       # (2 500 – 1 048) × 8 %
        self.assertEqual(r["ni_employeur"], D("312.45"))     # (2 500 – 417) × 15 %

    def test_codes(self):
        self.assertEqual(GB.analyser_code("1257L")["allocation_annuelle"], D("12579"))
        self.assertEqual(GB.analyser_code("K475")["allocation_annuelle"], D("-4759"))
        self.assertTrue(GB.analyser_code("S1257L")["ecosse"])
        self.assertEqual(GB.analyser_code("BR")["taux_unique"], D("20"))
        self.assertTrue(GB.analyser_code("NT")["exonere"])

    def test_pret_etudiant_plan_2(self):
        r = GB.calculer_paie(D("3000"), plan_pret="2")
        self.assertEqual(r["pret_etudiant"], D("49"))        # (3 000 – 2 448,75) × 9 %, arrondi à la livre

    def test_moins_de_21_ans(self):
        r = GB.calculer_paie(D("3000"), categorie_ni="M")
        self.assertEqual(r["ni_employeur"], D("0"))          # sous l'upper secondary threshold

    def test_ecritures_equilibrees(self):
        r = GB.calculer_paie(D("4200"), tax_code="S1257L", plan_pret="1", pret_postgrad=True,
                             voiture={"valeur_catalogue": D("40000"), "carburant": "electrique"})
        lignes = GB.ecritures_paie("employe", r["brut"], r["par_organisme"], r["impots_total"], r["net"],
                                   date_paiement=date(2026, 12, 31))
        self.assertTrue(equilibre(lignes))


class PaieEtatsUnisTests(SimpleTestCase):
    def test_single_4000(self):
        r = US.calculer_paie(D("4000"), statut_w4="single")
        # (4 000 × 12 – 8 600) = 39 400 → 1 240 + 12 % × (39 400 – 19 900) = 3 580 / 12
        self.assertEqual(r["precompte"], D("298.33"))
        self.assertEqual(r["social_security"], D("248.00"))
        self.assertEqual(r["medicare"], D("58.00"))

    def test_401k_reduit_l_impot_pas_la_fica(self):
        sans = US.calculer_paie(D("5000"))
        avec = US.calculer_paie(D("5000"), taux_401k=D("6"))
        self.assertLess(avec["precompte"], sans["precompte"])
        self.assertEqual(avec["social_security"], sans["social_security"])

    def test_plafond_social_security_et_futa(self):
        r = US.calculer_paie(D("10000"), cumul_annee={"brut": D("180000")})
        self.assertEqual(r["social_security"], D("279.00"))  # 4 500 × 6,2 %
        self.assertEqual(r["futa"], D("0"))
        self.assertEqual(r["medicare_additionnel"], D("0"))
        r = US.calculer_paie(D("10000"), cumul_annee={"brut": D("195000")})
        self.assertEqual(r["medicare_additionnel"], D("45.00"))  # 5 000 × 0,9 %

    def test_step2(self):
        self.assertGreater(US.calculer_paie(D("6000"), step2=True)["precompte"],
                           US.calculer_paie(D("6000"))["precompte"])

    def test_ecritures_equilibrees(self):
        r = US.calculer_paie(D("7000"), statut_w4="married", taux_401k=D("5"), taux_abondement_401k=D("4"),
                             taux_impot_etat=D("5"))
        lignes = US.ecritures_paie("employe", r["brut"], r["par_organisme"], r["impots_total"], r["net"],
                                   date_paiement=date(2026, 12, 31))
        self.assertTrue(equilibre(lignes))


class RegistrePaysTests(SimpleTestCase):
    def test_moteurs_et_devises(self):
        self.assertIs(moteur("FR"), FR)
        self.assertIsNone(moteur("BE"))
        self.assertEqual(regles_paie("GB")["devise_symbole"], "£")
        self.assertEqual(regles_paie("US")["devise_symbole"], "$")
        self.assertEqual(regles_paie("FR")["devise_symbole"], "€")

    def test_echeances(self):
        self.assertEqual(echeance("FR", "impot", 2026, 11), date(2026, 12, 15))
        self.assertEqual(echeance("GB", "impot", 2026, 11), date(2026, 12, 22))
        self.assertEqual(echeance("BE", "social", 2026, 11), date(2027, 1, 31))
        self.assertEqual(echeance("DE", "impot", 2026, 11), date(2026, 12, 10))
        self.assertEqual(echeance("DE", "social", 2026, 11), date(2026, 11, 26))
