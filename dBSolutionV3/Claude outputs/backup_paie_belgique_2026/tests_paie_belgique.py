"""Paie belge : barèmes 2027, et maintien des barèmes 2026 pour les anciennes paies."""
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

    def test_2026_inchange(self):
        r = B.calculer_paie(D(3000), date_paie=DEC, treizieme_mois={"reference": D(3000), "mois": 12})
        self.assertEqual(r["treizieme_mois"]["taux_precompte"], D("42.39"))
        self.assertEqual(B.parametres(DEC).ANNEE_PARAMETRES, 2026)
