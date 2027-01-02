"""Paie belge : barèmes 2026 mois par mois et barèmes 2027."""
from datetime import date
from decimal import Decimal as D
from unittest import TestCase

from utilisateurs import paie_belgique as B

JANV = date(2027, 1, 1)
DEC = date(2026, 12, 1)


class PaieBelgique2027(TestCase):
    def pp(self, brut, **kw):
        return B.calculer_paie(D(brut), date_paie=JANV, **kw)["precompte"]

    def test_precompte_exemples_publies(self):
        # Exemples de janvier 2027 calculés avec la formule-clé (isolé / un revenu / parent isolé, 2 enfants)
        for brut, isole, un_revenu, parent in [
                (2000, "3.27", "0", "0"), (2500, "192.47", "0", "1.47"), (3000, "400.73", "25.61", "209.73"),
                (3500, "576.08", "185.36", "385.08"), (4000, "783.59", "357.39", "592.59"),
                (5000, "1202.15", "752.35", "1011.15")]:
            self.assertAlmostEqual(self.pp(brut), D(isole), delta=D("0.02"))
            self.assertAlmostEqual(self.pp(brut, situation_familiale="marie_un_revenu"), D(un_revenu), delta=D("0.02"))
            self.assertAlmostEqual(self.pp(brut, nombre_enfants=2, parent_isole=True), D(parent), delta=D("0.02"))

    def test_precompte_sur_imposable(self):
        for imposable, attendu in [(2500, "343.87"), (3000, "557.87"), (3500, "794.56"), (4000, "1035.31"),
                                   (5000, "1520.07")]:
            self.assertEqual(B.precompte_professionnel(D(imposable), "isole", annee=2027), D(attendu))

    def test_bareme_continu(self):
        for a, b in zip(B.PARAMETRES_2027["BAREME"], B.PARAMETRES_2027["BAREME"][1:]):
            self.assertAlmostEqual(a[1] + (b[0] - a[0]) * a[2], b[1], delta=D("0.01"))

    def test_cotisation_speciale(self):
        c = lambda s, sit: B.cotisation_speciale_securite_sociale(D(s), sit, 2027)
        self.assertEqual(c(1900, "isole"), 0)
        self.assertEqual(c(1900, "marie_deux_revenus"), D("5.15"))
        self.assertEqual(c(1950, "marie_deux_revenus"), D("5.15"))
        self.assertEqual(c(3737, "isole"), D("27.35"))
        self.assertEqual(c(4100, "isole"), D("39.62"))
        self.assertEqual(c(7000, "isole"), D("60.94"))
        self.assertEqual(c(7000, "marie_un_revenu"), D("60.94"))
        self.assertEqual(c(7000, "marie_deux_revenus"), D("51.64"))

    def test_taux_exceptionnels(self):
        # 3 200 € : 33 381 € par an après ONSS
        self.assertEqual(B.taux_precompte_exceptionnel(3200, 2027), D("0.4341"))
        self.assertEqual(B.taux_precompte_exceptionnel(3200, 2027, pecule=True), D("0.3937"))

    def test_voiture(self):
        self.assertEqual(B.cotisation_co2(0, "electrique", True, 2027), D("35.29"))
        self.assertEqual(B.cotisation_co2(0, "essence", True, 2027), D("48.40"))
        self.assertEqual(B.cotisation_co2(120, "essence", True, 2027),
                         B.r2((D(1080) - 768) / 12 * D("1.6942") * D("5.5")))
        # 40 000 € × 6/7 × (5,5 + 0,1 × (116 − 66)) % / 12
        self.assertEqual(B.atn_voiture(D(40000), 116, "essence", JANV, JANV), D("300.00"))

    def test_minimums(self):
        self.assertEqual(B.minimum_cp("CP200", classe="A", annee=2027)[1], D("2340.37"))
        self.assertEqual(B.minimum_cp("CP200", classe="A", annee=2026)[1], D("2242.81"))
        self.assertEqual(B.minimum_cp("RMMMG", annee=2027)[1], D("2278.28"))

    def test_exceptionnel_2026(self):
        # Exemple publié : 3 200 € brut, employé sans enfant → 1 574,20 € net
        r = B.calculer_paie(D(3200), date_paie=DEC, treizieme_mois={"reference": D(3200), "mois": 12})
        self.assertEqual(r["treizieme_mois"]["net"], D("1574.20"))

    def test_precompte_2026_par_periode(self):
        for imposable, janvier, novembre in [(2500, "381.01", "372.54"), (3000, "596.93", "588.46"),
                                             (3500, "837.68", "829.20"), (4000, "1078.43", "1069.95"),
                                             (5000, "1572.77", "1564.29")]:
            self.assertEqual(B.precompte_professionnel(D(imposable), "isole", annee=date(2026, 1, 1)), D(janvier))
            self.assertEqual(B.precompte_professionnel(D(imposable), "isole", annee=date(2026, 10, 1)), D(janvier))
            self.assertAlmostEqual(B.precompte_professionnel(D(imposable), "isole", annee=date(2026, 11, 1)),
                                   D(novembre), delta=D("0.01"))

    def test_bonus_fiscal_aout(self):
        taux = lambda m: B.parametres(date(2026, m, 1)).BONUS_FISCAL_B
        self.assertEqual((taux(7), taux(8)), (D("0.5254"), D("0.63")))

    def test_bonus_emploi_novembre(self):
        # Exemple publié : 2 800 € → volet A 127,54 € et volet B 37,21 €
        self.assertEqual(B.bonus_emploi(2800, "employe", annee=date(2026, 11, 1)), (D("127.54"), D("37.21")))

    def test_bonus_emploi_continu(self):
        # À chaque période, chaque volet tombe à (presque) zéro au plafond
        for depuis, _v in B.PERIODES:
            p = B.parametres(depuis)
            for a, pa, b, pb in p.BONUS_EMPLOI.values():
                self.assertAlmostEqual(a, pa * (p.BONUS_A_S2 - p.BONUS_A_S1), delta=D("0.05"))
                self.assertAlmostEqual(b, pb * (p.BONUS_B_S2 - p.BONUS_B_S1), delta=D("0.05"))

    def test_avant_2026_inchange(self):
        p = B.parametres(date(2025, 12, 1))
        self.assertIsNone(p.CSSS)
        self.assertEqual(p.REDUCTION_QUOTITE_EXEMPTEE, D("2987.98"))
