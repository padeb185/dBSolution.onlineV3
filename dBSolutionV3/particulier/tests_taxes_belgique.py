"""Taxes belges : exemples publiés (SPW, décret flamand, calculateurs), hybrides et électriques."""
from datetime import date
from decimal import Decimal as D
from types import SimpleNamespace

from django.test import SimpleTestCase

from particulier.simulateur import simuler
from particulier.taxes_belgique import euronorme, mma_estimee, taxes

JOUR = date(2027, 1, 2)


def _t(region="wallonie", jour=JOUR, **p):
    return taxes({"energie": "essence", **p}, region, jour)


class TaxesBelgiqueTests(SimpleTestCase):
    def test_wallonie(self):
        self.assertEqual(_t(co2=130, kw=90, cylindree=1500, mma=1750)["achat"], D("468.89"))
        self.assertEqual(_t(co2=115, co2_norme="NEDC", kw=90, mma=1838)["achat"], D("515.20"))       # NEDC : ÷ 115
        self.assertEqual(_t(co2=136, kw=90, mma=1838, age=5)["achat"], D("283.36"))                  # 55 %
        self.assertEqual(_t(co2=50, kw=50, mma=1200)["achat"], D("50.00"))                           # plancher
        self.assertEqual(_t(co2=400, kw=400, mma=2500)["achat"], D("9000.00"))                       # plafond

    def test_wallonie_electrique(self):
        montants = [_t(energie="electrique", kw=kw, mma=1838)["achat"] for kw in (100, 150, 200, 300)]
        self.assertEqual(montants, [D("50.00"), D("257.91"), D("928.67"), D("1341.41")])
        lourde = _t(energie="electrique", kw=200, masse=2000, places=5)                              # MMA estimée 2500
        self.assertEqual(lourde["achat"], D("1263.15"))
        self.assertEqual(lourde["annuelle"], D("107.18"))

    def test_hybride_rechargeable(self):
        p = dict(energie="phev", co2=30, kw=215, cylindree=1998, mma=2400)
        self.assertEqual(len(_t(**p)["alertes"]), 2)                                                 # P.2 et CO2 simple
        complet = _t(**p, co2_simple=150, kw_thermique=135)
        self.assertEqual((complet["achat"], complet["alertes"]), (D("2971.50"), []))
        flandre = _t("flandre", **p, co2_simple=150)                                                 # valeur pondérée
        self.assertEqual((flandre["achat"], flandre["annuelle"]), (D("58.16"), D("156.73")))

    def test_bruxelles(self):
        self.assertEqual(_t("bruxelles", kw=90, cylindree=1500)["achat"], D("634.89"))
        self.assertEqual(_t("bruxelles", kw=200, cylindree=3000, age=8)["achat"], D("2543.14"))
        self.assertEqual(_t("bruxelles", kw=200, cylindree=3000, age=15)["achat"], D("78.88"))
        self.assertEqual(_t("bruxelles", energie="gpl", kw=90, cylindree=1500)["achat"], D("252.67"))
        self.assertEqual(_t("bruxelles", energie="electrique", kw=300)["achat"], D("78.88"))

    def test_flandre_biv(self):
        en_2026 = date(2026, 12, 1)
        self.assertEqual(_t("flandre", en_2026, co2=120)["achat"], D("254.33"))
        self.assertEqual(_t("flandre", en_2026, co2=130)["achat"], D("393.53"))
        self.assertGreater(_t("flandre", co2=130)["achat"], D("393.53"))                             # q augmente chaque année
        self.assertEqual(_t("flandre", energie="electrique", kw=200)["achat"], D("61.50"))

    def test_flandre_annuelle_exemples_du_decret(self):
        """Exposé des motifs : 95,68 €, 9 536,12 € et 503,65 €, avant les 10 % d'opdeciem."""
        fiat = _t("flandre", co2=107, cylindree=999, mma=1730, age=4.4)
        svj = _t("flandre", co2=486, cylindree=6498, mma=2100, age=5.8)
        mondeo = _t("flandre", energie="diesel", co2=159, co2_norme="NEDC", cylindree=2179, mma=2210, age=15.7)
        self.assertEqual([x["annuelle"] for x in (fiat, svj, mondeo)], [D("105.25"), D("10489.73"), D("554.02")])
        self.assertEqual(_t("flandre", energie="electrique")["annuelle"], D("107.16"))

    def test_donnees_manquantes_signalees(self):
        self.assertEqual(len(_t()["alertes"]), 3)                                                    # CO2, puissance, poids
        self.assertEqual(mma_estimee(1400, 5), 1900)
        self.assertEqual(mma_estimee(1400, 7), 2080)
        self.assertEqual([euronorme(date(a, 6, 1)) for a in (1990, 2003, 2012, 2020)], [0, 3, 5, 6])

    def test_simulateur(self):
        r = simuler({"pays": "BE", "region": "wallonie", "energie": "essence", "prix": 20000, "co2": "130", "kw": "90",
                     "cylindree": "1500", "mma": "1750"})
        self.assertEqual(r["taxes_achat"]["lignes"][0]["montant"], D("468.89"))
        self.assertEqual(r["taxe_annuelle"], D("313.24"))
        self.assertEqual([g["code"] for g in r["belgique"]["regions"]], ["wallonie", "bruxelles", "flandre"])
        self.assertIsNone(simuler({"pays": "FR", "prix": 1})["belgique"])


class MoteursVarianteTests(SimpleTestCase):
    def _m(self, type_moteur, carburant, ch, litres=2.0):
        return SimpleNamespace(pk=f"{type_moteur}{ch}", type_moteur=type_moteur, carburant=carburant, puissance_ch=ch,
                               cylindree_l=litres, distribution="CHAINE", intervalle_km_entretien=15000, code_moteur="X")

    def test_energie_et_puissance(self):
        from core.views_simulateur_achat import moteurs_variante as mv
        v = lambda kwh=None: SimpleNamespace(capacite_batterie=kwh)  # noqa: E731
        self.assertEqual([(x["energie"], x["ch"], x["kw"]) for x in mv(v(), [self._m("TURBO", "ESS", 150)])],
                         [("essence", 150, 110)])
        self.assertEqual(mv(v(1), [self._m("HYB_E", "ESS", 122)])[0]["energie"], "hybride")
        self.assertEqual(mv(v(12), [self._m("HYB_TE", "ESS", 292)])[0]["energie"], "phev")
        self.assertEqual(mv(v(75), [self._m("ELEC", "ELEC", 300, 0)])[0]["energie"], "electrique")
        mixte = mv(v(12), [self._m("TURBO", "ESS", 184), self._m("ELEC", "ELEC", 113, 0)])
        self.assertEqual([(x["energie"], x["kw_thermique"]) for x in mixte], [("phev", 135)])
        self.assertEqual(len(mv(v(), [self._m("TURBO", "ESS", 150), self._m("TURBO", "DSL", 150)])), 2)
