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
