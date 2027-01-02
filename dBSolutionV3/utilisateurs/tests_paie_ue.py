# -*- coding: utf-8 -*-
"""
Tests des paies européennes (utilisateurs/paie_ue), sans base de données :
    python manage.py test utilisateurs.tests_paie_ue
Chaque pays est contrôlé avec un exemple publié (source dans le module du pays).
"""
from datetime import date
from decimal import Decimal as D

from django.test import SimpleTestCase

from .paie_pays import a_moteur_national, echeance, moteur, periode, regles_paie
from .paie_ue import PAYS, module

JANVIER = date(2027, 1, 31)


def paie(pays, brut, date_paie=JANVIER, **k):
    communs = {c: k.pop(c) for c in ("statut", "regime_travail", "atn_autres", "enfants", "heures_sup",
                                     "majoration_heures_sup", "taux_horaire", "cumul_annee") if c in k}
    return moteur(pays).calculer_paie(D(str(brut)), date_paie=date_paie, parametres=k, **communs)


class SocleTests(SimpleTestCase):
    def test_registre(self):
        for cc in PAYS:
            m = module(cc)
            self.assertEqual(m.CODE, cc)
            self.assertTrue(a_moteur_national(cc))
            r = regles_paie(cc)
            self.assertTrue(r["moteur_national"] and r["note"] and r["conseil"])
            for cle in ("impot", "social"):
                self.assertGreater(echeance(cc, cle, 2027, 12), date(2027, 12, 1))
                self.assertEqual(len(periode(cc, cle, 2027, 3)), 2)
            for o in m.OPTIONS:
                self.assertIn(o.type, ("decimal", "entier", "bool", "choix"))
                if o.type == "choix":
                    self.assertIn(o.defaut, [c[0] for c in o.choix])

    def test_equilibre_et_coherence(self):
        """Débit = crédit, net = brut − retenues, coût = brut + charges, pour tous les pays et plusieurs cas."""
        for cc in PAYS:
            mo = moteur(cc)
            bas = max(mo.MINIMUM_HORAIRE * mo.HEURES_MOIS_TEMPS_PLEIN, D("1000"))
            for facteur in (D("0.5"), D("1"), D("2.35"), D("9")):
                for k in ({}, {"prime": "1500"}, {"statut": "dirigeant"}, {"atn_autres": D("200"), "enfants": 2},
                          {"regime_travail": D("50"), "heures_sup": D("4"), "taux_horaire": D("20"),
                           "majoration_heures_sup": 50}):
                    r = paie(cc, (bas * facteur).quantize(D("0.01")), **dict(k))
                    sal = sum(o["sal"] for o in r["par_organisme"].values())
                    pat = sum(o["pat"] for o in r["par_organisme"].values())
                    self.assertEqual(r["net"], r["brut"] - sal - r["precompte"], cc)
                    self.assertEqual(r["brut_employeur"], r["brut"] + pat, cc)
                    L = mo.ecritures_paie(k.get("statut", "employe"), r["brut"], r["par_organisme"],
                                          r["precompte"], r["net"], date_paiement=JANVIER)
                    self.assertEqual(sum(l["debit"] for l in L), sum(l["credit"] for l in L), cc)
                    fiche = mo.lignes_fiche(r, lambda libelle, **kw: dict(kw, libelle=libelle), D("20"))
                    self.assertTrue(any(l.get("montant") == r["net"] for l in fiche), cc)

    def test_net_croissant(self):
        for cc in PAYS:
            mo = moteur(cc)
            bas = max(mo.MINIMUM_HORAIRE * mo.HEURES_MOIS_TEMPS_PLEIN, D("1000"))
            nets = [paie(cc, (bas * i / 10).quantize(D("0.01")))["net"] for i in range(10, 100)]
            self.assertEqual(nets, sorted(nets), cc)

    def test_annee_sans_bareme_signalee(self):
        r = paie("LU", 3000, date_paie=date(2026, 12, 31))
        fiche = moteur("LU").lignes_fiche(r, lambda libelle, **kw: dict(kw, libelle=libelle))
        self.assertTrue(any("2026" in str(l["libelle"]) for l in fiche))


class LuxembourgTests(SimpleTestCase):
    def test_salaire_minimum(self):
        r = paie("LU", "2876.60")
        self.assertEqual(r["onss"], D("366.04"))
        self.assertEqual(r["net"], D("2597.76"))                 # financialservices.lu

    def test_4000(self):
        self.assertAlmostEqual(paie("LU", 4000)["net"], D("3149"), delta=D("1"))      # luxsearch.eu

    def test_bareme(self):
        from .paie_ue.lu import impot_classe1, _classe1a
        self.assertEqual(impot_classe1(D("50000")), D("7079.40"))
        self.assertEqual(_classe1a(D("27130")), 0)

    def test_employeur(self):
        r = paie("LU", "2876.60", mutualite="2")
        self.assertEqual(r["taux_patronal"], D("13.42"))         # 13,29 % en 2026 + 0,125 point de maladie


class PaysBasTests(SimpleTestCase):
    def test_nets_publies(self):
        for brut, net in ((2000, "1924.58"), (4000, "3205.50"), (8000, "5106")):       # nettonu.nl, nettoinzicht.nl
            self.assertAlmostEqual(paie("NL", brut)["net"], D(net), delta=D("0.70"))

    def test_employeur(self):
        r = paie("NL", 4000, prime=3840)
        self.assertAlmostEqual(r["cotisations_patronales"], D("1399.44"), delta=D("0.03"))   # 17,85 %
        self.assertEqual(paie("NL", 4000, statut="dirigeant")["cotisations_patronales"], 0)


class SuisseTests(SimpleTestCase):
    def test_exemple_6000(self):
        r = paie("CH", 6000, treize=False, age_lpp="35", taux_anp="1", taux_ap="0.1", taux_ijm_salarie="0.5",
                 taux_ijm_employeur="0.5", taux_caf="1.2", frais_admin="3")
        self.assertEqual(r["net"], D("5338.00"))                 # saldato.ch
        self.assertEqual(r["cotisations_patronales"], D("699.08"))

    def test_lpp(self):
        from .paie_ue.ch import salaire_coordonne
        self.assertEqual(salaire_coordonne(D("23040")), 0)
        self.assertEqual(salaire_coordonne(D("25000")), D("3840"))
        self.assertEqual(salaire_coordonne(D("200000")), D("65280"))


class EspagneTests(SimpleTestCase):
    def test_taux_publies(self):
        """numio.es, somostuweblocal.es, hersala.com (algorithme AEAT 2027)."""
        from .paie_ue.es import taux_retenue
        for annuel, enfants, taux in ((18004, 0, "0"), (19000, 0, "3.83"), (20000, 0, "7.03"), (24000, 0, "13.50"),
                                      (30000, 0, "16.41"), (30000, 2, "14.79"), (35000, 0, "18.07"),
                                      (35000, 1, "17.42"), (35000, 2, "16.69")):
            self.assertEqual(taux_retenue(D(annuel), D(annuel) * D("0.0652"), enfants), D(taux), (annuel, enfants))

    def test_cotisations(self):
        r = paie("ES", "2000", pagas="12", taux_at="1.50")
        self.assertEqual(r["onss"], D("130.40"))                       # 6,52 %
        self.assertEqual(r["cotisations_patronales"], D("644.60"))     # 32,23 % (berenguerassessors.com)

    def test_paga_extra_non_cotisee(self):
        a, b = paie("ES", 2000), paie("ES", 2000, prime=2000)
        self.assertEqual(a["onss"], b["onss"])
        self.assertEqual(b["precompte"], 2 * a["precompte"])

    def test_solidarite(self):
        r = paie("ES", 7500, pagas="12")
        self.assertTrue(any("solidaridad" in l["libelle"] for l in r["lignes_cotisations"]))


class ItalieTests(SimpleTestCase):
    def test_ral_30000(self):
        """stipendee.it : RAL 30 000 €, INPS 9,76 %, 14 mensualités, IRPEF annuelle 3 167 €."""
        m = (D("30000") / 14).quantize(D("0.01"))
        o = dict(mensilita="14", inps_salarie="9.76")
        sans, avec = paie("IT", m, **o), paie("IT", m, prime=m, **o)
        annuel = 12 * sans["precompte"] + 2 * (avec["precompte"] - sans["precompte"])
        self.assertAlmostEqual(annuel, D("3167"), delta=D("1"))
        self.assertAlmostEqual(12 * sans["net"] + 2 * (avec["net"] - sans["net"]), D("23905"), delta=D("2"))

    def test_bas_revenus(self):
        r = paie("IT", 1000)
        self.assertLess(r["precompte"], 0)                             # somme exonérée et trattamento integrativo
        self.assertGreater(r["net"], D("1000") - r["onss"])

    def test_employeur_artisan(self):
        self.assertEqual(paie("IT", 2000, statut="ouvrier")["cotisations_patronales"], D("547.60"))


class PortugalTests(SimpleTestCase):
    def test_salaire_minimum(self):
        r = paie("PT", 970)
        self.assertEqual((r["precompte"], r["net"]), (D("22"), D("841.30")))     # gestorfinanceiro.pt

    def test_1300(self):
        self.assertEqual(paie("PT", 1300)["precompte"], D("119"))      # 1 300 × 24,1 % − 193,33 = 119,97

    def test_subsidio_autonome(self):
        a, b = paie("PT", 1300), paie("PT", 1300, prime=1300)
        self.assertEqual(b["precompte"], 2 * a["precompte"])


class GreceTests(SimpleTestCase):
    AVRIL = date(2027, 4, 30)

    def test_tableau_publie(self):
        """misthos2027.gr, à partir d'avril 2027, 14 salaires."""
        for brut, enfants, net in ((920, 0, "775.35"), (1500, 0, "1170.63"), (1500, 1, "1191.27"), (2000, 2, "1557.23"),
                                   (3000, 0, "2081.25"), (2500, 3, "2092.65"), (5000, 0, "3132.50"), (5000, 1, "3161.07")):
            r = paie("GR", brut, date_paie=self.AVRIL, enfants=enfants)
            self.assertAlmostEqual(r["net"], D(net), delta=D("0.02"), msg=(brut, enfants))

    def test_jeunes(self):
        for age, net in (("25", "1698.74"), ("26", "1570.17")):
            self.assertAlmostEqual(paie("GR", 2000, date_paie=self.AVRIL, age=age)["net"], D(net), delta=D("0.02"))

    def test_employeur(self):
        self.assertEqual(paie("GR", 1500)["brut_employeur"], D("1826.85"))


class AutricheTests(SimpleTestCase):
    def test_nets_publies(self):
        """finanzgeier.at, buchhaltung-lernen.at, finanz.at."""
        self.assertEqual(paie("AT", 3000)["net"], D("2184.35"))
        self.assertEqual(paie("AT", 3000, vienne=True)["net"], D("2179.10"))
        self.assertEqual(paie("AT", 3500)["net"], D("2471.11"))

    def test_sonderzahlungen(self):
        sans = paie("AT", 3500)["net"]
        self.assertAlmostEqual(paie("AT", 3500, prime=3500)["net"] - sans, D("2765.60"), delta=D("0.01"))
        self.assertAlmostEqual(paie("AT", 3500, prime=3500, premiere_sz=False)["net"] - sans, D("2728.40"), delta=D("0.01"))

    def test_chomage_par_paliers(self):
        from .paie_ue.at import taux_chomage
        self.assertEqual([taux_chomage(D(b), n) for b, n in ((2327, 0), (2327, 1), (2400, 0), (2400, 1), (2540, 0))],
                         [D("0.5"), D("1"), D("1.5"), D("2"), D("2.95")])


class IrlandeTests(SimpleTestCase):
    def test_nets_annuels_publies(self):
        """irishpaye.ie : célibataire, sans pension (neuf mois à 4,35 % et trois mois à 4,50 %)."""
        for brut, net in ((25000, "22833.30"), (35000, "30147.56"), (45000, "37408.81"), (55000, "42970.06"),
                          (70000, "50861.93"), (90000, "60386.63"), (120000, "74670.38")):
            m = (D(brut) / 12).quantize(D("0.01"))
            total = sum(paie("IE", m, date_paie=date(2027, i, 28), myfuturefund=False)["net"] for i in range(1, 13))
            self.assertAlmostEqual(total, D(net), delta=D("0.60"), msg=brut)

    def test_employeur(self):
        self.assertEqual(paie("IE", 2600, myfuturefund=False)["cotisations_patronales"], D("237.90"))    # 600 €/semaine
        self.assertEqual(paie("IE", 3000, myfuturefund=False)["cotisations_patronales"], D("342.00"))
        self.assertEqual(paie("IE", 3000, statut="dirigeant")["cotisations_patronales"], 0)


class DanemarkTests(SimpleTestCase):
    def test_carte_impot(self):
        r = paie("DK", 40000, traekprocent=38, fradrag=8000)
        self.assertEqual(r["onss"], D("99"))
        # AM 8 % de 39 901 = 3 192 ; A-skat 38 % de (39 901 − 3 192 − 8 000) = 10 909
        self.assertEqual(r["precompte"], D("3192") + D("10909"))

    def test_sans_carte(self):
        r = paie("DK", 40000)
        self.assertEqual(r["precompte"], D("3192") + D("20190"))

    def test_echeances(self):
        self.assertEqual([echeance("DK", "social", 2027, m) for m in (2, 5, 8, 11)],
                         [date(2027, 7, 1), date(2027, 10, 1), date(2028, 1, 1), date(2028, 4, 1)])


class SuedeTests(SimpleTestCase):
    def test_tables_publiees(self):
        """finanstid.se (table 32), hurbra.se (table 33), nu.se (tables 29, 34 et 36)."""
        for tabell, salaire, impot in ((32, 30000, 5696), (32, 35000, 6915), (32, 40000, 8132), (33, 30000, 5871),
                                       (33, 32000, 6373), (33, 35000, 7127), (33, 40000, 8382), (29, 35000, 6277),
                                       (34, 30000, 6046), (36, 40000, 9132)):
            self.assertEqual(paie("SE", salaire, tabell=str(tabell))["precompte"], D(impot), (tabell, salaire))

    def test_employeur(self):
        self.assertEqual(paie("SE", 35000)["cotisations_patronales"], D("10997"))
        self.assertAlmostEqual(paie("SE", 28000, age="jeune")["cotisations_patronales"], D("6145.10"), delta=D("0.01"))
        self.assertEqual(paie("SE", 28000, age="jeune", date_paie=date(2027, 10, 31))["cotisations_patronales"], D("8797.60"))


class FinlandeTests(SimpleTestCase):
    def test_cotisations(self):
        r = paie("FI", 3000, taux="20", tyel_employeur="17.10", accident="0", vie_groupe="0")
        self.assertEqual(r["onss"], D("241.20"))                       # 7,30 % + 0,74 %
        self.assertEqual(r["cotisations_patronales"], D("576.90"))     # 513 + 56,10 + 7,80 (yrityksen-perustaminen.net)
        self.assertEqual(r["precompte"], D("600.00"))

    def test_taux_additionnel_et_sans_carte(self):
        r = paie("FI", 3000, taux="20", limite="36000", taux_additionnel="40", cumul_annee={"brut": D("35000")})
        self.assertEqual(r["precompte"], D("1000.00"))                 # 1 000 × 20 % + 2 000 × 40 %
        self.assertEqual(paie("FI", 3000)["precompte"], D("1800.00"))


class PologneTests(SimpleTestCase):
    def test_tableau_publie(self):
        """serwiskadrowego.pl : net avec PIT-2, sans PIT-2, avec exonération, coût de l'employeur."""
        for brut, net, sans, zero, cout in ((4950, "3703.93", "3403.93", "3886.93", "5963.77"),
                                            (7000, "5101.67", "4801.67", "5496.67", "8433.60"),
                                            (10000, "7147.39", "6847.39", "7852.39", "12048.00"),
                                            (15000, "10555.58", "10255.58", "11778.58", "18072.00")):
            r = paie("PL", brut)
            self.assertAlmostEqual(r["net"], D(net), delta=D("0.01"))
            self.assertAlmostEqual(r["brut_employeur"], D(cout), delta=D("0.02"))
            self.assertAlmostEqual(paie("PL", brut, pit2=False)["net"], D(sans), delta=D("0.01"))
            self.assertAlmostEqual(paie("PL", brut, zero_pit=True)["net"], D(zero), delta=D("0.01"))

    def test_exemple_ppk(self):
        r = paie("PL", 7050, atn_autres=D("160"), ppk_salarie="2", ppk_employeur="1.5")
        self.assertEqual((r["imposable"], r["precompte"]), (D("6080"), D("430")))
        self.assertAlmostEqual(r["net"], D("7050") - D("988.50") - D("559.94") - 430 - D("144.20"), delta=D("0.02"))

    def test_seuil_et_plafond(self):
        r = paie("PL", 15000, cumul_annee={"brut": D("295000")}, date_paie=date(2027, 12, 31))
        base = next(l["base"] for l in r["lignes_cotisations"] if "emerytalna" in l["libelle"])
        self.assertEqual(base, D("5990"))
        self.assertGreater(r["precompte"], D("4000"))                  # 32 %


class TchequieTests(SimpleTestCase):
    def test_tableau_publie(self):
        """pteurope.cz."""
        for brut, net, cout in ((24900, 20846, 33317), (30000, 24590, 40140), (45000, 35600, 60210),
                                (100000, 75970, 133800), (160000, 119609, 214080), (200000, 145769, 267600)):
            r = paie("CZ", brut)
            self.assertEqual((r["net"], r["brut_employeur"]), (D(net), D(cout)), brut)

    def test_enfants_et_bonus(self):
        for n, net in ((1, 36867), (2, 38727), (3, 41047)):
            self.assertEqual(paie("CZ", 45000, enfants=n)["net"], D(net))


class SlovaquieTests(SimpleTestCase):
    def test_exemples_publies(self):
        """fakturaonline.sk, tomaskost.sk, akosizarobitpeniaze.sk."""
        r = paie("SK", 972)
        self.assertEqual(r["net"], D("772.11"))
        self.assertAlmostEqual(r["brut_employeur"], D("1323.85"), delta=D("0.04"))
        self.assertEqual(paie("SK", 972, vyhlasenie=False)["net"], D("673.95"))
        self.assertEqual(paie("SK", 972, bonus="100")["net"], D("872.11"))
        self.assertEqual(paie("SK", 1800, bonus="200", plafond_bonus="36")["net"], D("1546.21"))
        self.assertEqual(paie("SK", 1500)["net"], D("1138.20"))


class HongrieTests(SimpleTestCase):
    def test_exemples_publies(self):
        """berfigyelo.hu, szamolunk.hu, berkalkulator.com, mennyimarad.com."""
        for brut, net in ((347000, 251575), (396000, 281220), (450000, 313890), (500000, 344140), (700000, 465500)):
            self.assertEqual(paie("HU", brut)["net"], D(net))

    def test_famille(self):
        r = paie("HU", 500000, enfants=2, jovairas=False)
        self.assertAlmostEqual(r["net"], D("412498"), delta=D("3"))    # berkalkulator.com
        self.assertEqual(paie("HU", 500000)["cotisations_patronales"], D("65000"))


class SlovenieTests(SimpleTestCase):
    def test_tableau_publie(self):
        """izracunplace.si."""
        for brut, net, cout in ((2000, "1322.83", "2342.00"), (2500, "1607.36", "2927.50"), (3500, "2176.42", "4098.50"),
                                (4000, "2459.96", "4684.00"), (5000, "2975.19", "5855.00")):
            r = paie("SI", brut)
            self.assertAlmostEqual(r["net"], D(net), delta=D("0.03"))
            self.assertAlmostEqual(r["brut_employeur"], D(cout), delta=D("0.03"))

    def test_supplement_bas_revenus(self):
        self.assertAlmostEqual(paie("SI", "1536.71")["net"], D("1045"), delta=D("0.5"))       # karlion.si


class CroatieTests(SimpleTestCase):
    def test_exemples_publies(self):
        """dina.hr, netoplaca.hr, assemblio.hr."""
        r = paie("HR", 1130)
        self.assertEqual((r["net"], r["brut_employeur"]), (D("853.40"), D("1316.45")))
        for brut, taux, net in ((1130, "23", "843.90"), (1130, "15", "869.24"), (1130, "21", "850.23"),
                                (1800, "23", "1246.80"), (1800, "20", "1272.00")):
            self.assertEqual(paie("HR", brut, taux_bas=taux)["net"], D(net))

    def test_reduction(self):
        from .paie_ue.hr import reduction
        self.assertEqual([reduction(D(x)) for x in (250, 500, 1100, 1300, 2000)], [250, 300, 100, 0, 0])


class RoumanieTests(SimpleTestCase):
    def test_tableau_publie(self):
        """calculatorsalariunet.ro, digigov.ro, e-hr.ro."""
        for brut, net, cout in ((4325, 2699, 4418), (4500, 2710, 4601), (5000, 2981, 5113), (6000, 3523, 6135),
                                (8000, 4680, 8180), (10000, 5850, 10225), (20000, 11700, 20450)):
            r = paie("RO", brut)
            self.assertEqual((r["net"], r["brut_employeur"]), (D(net), D(cout)), brut)
        self.assertEqual(paie("RO", 4325, netaxabil=False)["net"], D("2616"))

    def test_deducere(self):
        from .paie_ue.ro import deducere
        self.assertEqual([deducere(D("4325"), n).quantize(D("1")) for n in (0, 1, 2, 3, 4, 5)],
                         [865, 1081, 1298, 1514, 1946, 1946])
        self.assertEqual(deducere(D("5000")), D("562.25"))


class BulgarieTests(SimpleTestCase):
    def test_exemples_publies(self):
        """registri.bg, nit.bg."""
        for brut, net in ((660, "512.14"), (1500, "1163.97"), (3000, "2402.35")):
            self.assertAlmostEqual(paie("BG", brut)["net"], D(net), delta=D("0.02"))

    def test_employeur(self):
        self.assertAlmostEqual(paie("BG", 1500)["cotisations_patronales"], D("285.30"), delta=D("0.02"))  # 18,52 + 0,5 %
        self.assertAlmostEqual(paie("BG", 1500, avant_1960=True)["onss"], D("206.70"), delta=D("0.02"))


class ChypreTests(SimpleTestCase):
    def test_tableau_publie(self):
        """heilsarecruitment.com, montants annuels."""
        for brut, net, cout in ((20000, 17710, 23080), (30000, 25652, 34620), (50000, 39093, 57700), (80000, 58119, 91586),
                                (100000, 70801, 112566)):
            r = paie("CY", (D(brut) / 12).quantize(D("0.01")))
            self.assertAlmostEqual(r["net"] * 12, D(net), delta=D("1"))
            self.assertAlmostEqual(r["brut_employeur"] * 12, D(cout), delta=D("1"))

    def test_treizieme_mois(self):
        """Douze mois et un 13e donnent le même net annuel que la table."""
        m = (D("40000") / 13).quantize(D("0.01"))
        sans, avec = paie("CY", m), paie("CY", m, prime=m)
        self.assertAlmostEqual(11 * sans["net"] + avec["net"], D("32565"), delta=D("1"))


class MalteTests(SimpleTestCase):
    def test_exemple_publie(self):
        """myrent.mt : 2 500 €, mois de quatre lundis (février 2027) et de cinq lundis (mars)."""
        r = paie("MT", 2500, date_paie=date(2027, 2, 28))
        self.assertEqual((r["precompte"], r["onss"], r["net"]), (D("342"), D("229.72"), D("1928.28")))
        self.assertEqual(paie("MT", 2500, date_paie=date(2027, 3, 31))["onss"], D("287.15"))
        self.assertEqual(r["cotisations_patronales"], D("229.72") + 4 * D("1.72"))

    def test_lundis(self):
        from .paie_ue.mt import cotisation_hebdo, lundis
        self.assertEqual([m for m in range(1, 13) if lundis(2027, m) == 5], [3, 5, 8, 11])
        self.assertEqual([cotisation_hebdo(D(x)) for x in ("239.85", "400", "900")], [D("23.99"), D("40.00"), D("57.43")])

    def test_salaire_minimum_non_impose(self):
        self.assertEqual(paie("MT", "1039.35")["precompte"], 0)


class EstonieTests(SimpleTestCase):
    def test_exemple_publie(self):
        r = paie("EE", 2000)                                           # palgakalkulaator.ee
        self.assertEqual((r["net"], r["brut_employeur"]), (D("1657.84"), D("2676.00")))

    def test_sotsiaalmaks_minimum(self):
        self.assertEqual(paie("EE", 500)["cotisations_patronales"], D("316.18"))      # 312,18 + 4,00


class LettonieTests(SimpleTestCase):
    def test_exemples_publies(self):
        """erekini.eu."""
        self.assertEqual(paie("LV", 1500)["net"], D("1145.51"))
        r = paie("LV", 820)
        self.assertEqual((r["net"], r["cotisations_patronales"]), (D("692.11"), D("193.80")))


class LituanieTests(SimpleTestCase):
    def test_tableau_publie(self):
        """pigiausikreditai.lt."""
        for brut, net, cout in ((1245, "902.63", "1267.04"), (1500, "1031.91", "1526.55"), (2000, "1285.41", "2035.40"),
                                (2500, "1538.91", "2544.25"), (3000, "1815.00", "3053.10"), (4000, "2420.00", "4070.80")):
            r = paie("LT", brut)
            self.assertEqual((r["net"], r["brut_employeur"]), (D(net), D(cout)), brut)

    def test_progressif(self):
        r = paie("LT", 10000, cumul_annee={"brut": D("90000")})
        self.assertEqual(r["precompte"], D("2460.13"))                 # 797,40 × 20 % + 9 202,60 × 25 %
