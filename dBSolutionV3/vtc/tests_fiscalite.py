"""Imposition et rentabilité VTC par période."""
from datetime import date
from decimal import Decimal as D
from types import SimpleNamespace as NS

from django.test import SimpleTestCase

from . import fiscalite as f


def R(debut, fin=None, courses=1, km=10, brut="20", tva="0", commission="5", net="15", revenu="15"):
    return NS(date_debut=debut, date_fin=fin, nb_courses=courses, km=km, montant_brut=D(brut), tva=D(tva),
              commission=D(commission), pourboires=D("0"), net=D(net), redevance=None, revenu_societe=D(revenu),
              vehicule_id=None)


class PeriodesTests(SimpleTestCase):
    def test_jours_travailles(self):
        rel = [R(date(2026, 3, 1)), R(date(2026, 3, 1)), R(date(2026, 3, 2), date(2026, 3, 4))]
        self.assertEqual(f.jours_travailles(rel), 4)
        self.assertEqual(f.jours_travailles(rel, date(2026, 3, 3), date(2026, 3, 31)), 2)

    def test_mois(self):
        self.assertEqual(f.mois_periode(date(2026, 1, 1), date(2026, 12, 31)), D("11.99"))
        self.assertEqual(f.mois_periode(date(2026, 2, 1), date(2026, 1, 1)), D("0"))


class ImpotsTests(SimpleTestCase):
    soc = NS(est_independant=False)

    def test_belgique(self):
        ex = NS(taux_reduit=True, hebesatz=None)
        self.assertEqual(f.impot_resultat(D("120000"), "BE", self.soc, ex, 2026)["total"], D("25000.00"))
        ex.taux_reduit = False
        self.assertEqual(f.impot_resultat(D("120000"), "BE", self.soc, ex, 2026)["total"], D("30000.00"))

    def test_france(self):
        ex = NS(taux_reduit=True, hebesatz=None)
        self.assertEqual(f.impot_resultat(D("50000"), "FR", self.soc, ex, 2026)["total"], D("8250.00"))

    def test_allemagne(self):
        ex = NS(taux_reduit=True, hebesatz=400)
        i = f.impot_resultat(D("100000"), "DE", self.soc, ex, 2026)
        self.assertEqual(i["total"], D("29825.00"))   # 15 000 + 825 + 14 000

    def test_perte_et_pays_inconnu(self):
        ex = NS(taux_reduit=True, hebesatz=None)
        self.assertEqual(f.impot_resultat(D("-500"), "BE", self.soc, ex, 2026)["total"], D("0.00"))
        self.assertFalse(f.impot_resultat(D("1000"), "US", self.soc, ex, 2026)["calcule"])

    def test_taxe_bruxelles(self):
        self.assertEqual(f.taxe_vtc_annuelle(NS(taxe_vehicule=None, region="BXL"), "BE"), (D("614.32"), "bruxelles"))
        self.assertEqual(f.taxe_vtc_annuelle(NS(taxe_vehicule=D("650"), region="BXL"), "BE"), (D("650.00"), "saisi"))
        self.assertEqual(f.taxe_vtc_annuelle(None, "FR"), (D("0.00"), None))


class TableauTests(SimpleTestCase):
    def synthese(self, courses, km, revenu, resultat, jt, jc, mois):
        z = D("0")
        t = {"nb_courses": courses, "km": km, "montant_brut": D(revenu) * 2, "commission": z, "net": D(revenu)}
        return {"totaux": t, "revenu": D(revenu), "energie": D("100"), "entretien": z, "annuels": z, "taxe_vtc": z,
                "amortissement": D("365"), "resultat": D(resultat), "impot": {"total": z}, "apres_impot": D(resultat),
                "jours_travailles": jt, "jours_calendrier": jc, "mois": D(mois)}

    def test_colonnes(self):
        a = self.synthese(200, 2000, "4000", "3535", 20, 365, "12")
        b = self.synthese(100, 1000, "2000", "1535", 10, 365, "12")
        t = f.tableau_periodes(a, [b, a])
        amort = next(l for l in t["lignes"] if l["cle"] == "amortissement")
        self.assertEqual((amort["jour_calendrier"], amort["mois"], amort["annee"], amort["tout"]),
                         (D("1"), D("365") / 12, D("365"), D("730")))
        courses = next(l for l in t["lignes"] if l["cle"] == "courses")
        self.assertEqual(courses["jour_travaille"], D("10"))
        self.assertEqual(t["moyennes"]["km_course"], (D("10"), D("10")))
        self.assertEqual(t["moyennes"]["courses_jour"], (D("10"), D("10")))


class StatistiquesTests(SimpleTestCase):
    def test_camembert(self):
        from .camembert import camembert_3d, regrouper
        self.assertEqual(camembert_3d([("A", 0)]), "")
        svg = camembert_3d([("A", 3), ("B", 1)], "€")
        self.assertIn("<svg", svg)
        self.assertEqual(svg.count("<path"), 3)   # 2 faces ; seule A (de midi à 9 h) a une paroi à l avant
        self.assertEqual(regrouper([(str(i), i + 1) for i in range(10)], 4, "X")[-1], ("X", 28.0))

    def test_jours_semaine(self):
        from .statistiques import courses_par_jour_semaine
        r = NS(date_debut=date(2026, 12, 7), date_fin=date(2026, 12, 8), nb_courses=10)   # lundi, mardi
        self.assertEqual(dict(courses_par_jour_semaine([r])), {0: D("5"), 1: D("5")})


class ManquantsTests(SimpleTestCase):
    def test_detail_avec_codes(self):
        from . import calculs, reglementation as reg
        v = NS(pk="v1")
        doc = NS(cible=reg.VEHICULE, chauffeur_id=None, vehicule_id="v1", type_document="VIGNETTE")
        d = calculs.manquants_detail("BE", reg.VEHICULE, [v], [doc])
        self.assertEqual([c for c, _l in d[0]["docs"]], ["ASSURANCE_VEHICULE"])
        self.assertEqual(d[0]["cible"], reg.VEHICULE)


class SimulateurTests(SimpleTestCase):
    base = {"prix_htva": D("30000"), "taux_tva": D("21"), "tva_deductible": D("100"), "duree_mois": 48,
            "km_an": 50000, "jours_travailles_an": 230, "valeur_revente": D("10000"), "frais_annuels": D("2000"),
            "taux_impot": None, "apport_credit": D("0"), "taux_credit": D("0"), "apport_leasing": D("0"),
            "taux_leasing": D("0"), "valeur_residuelle": D("3000"), "loyer_renting": D("700"),
            "apport_renting": D("0"), "renting_services": True}

    def test_sans_interets(self):
        from .simulateur import simuler
        m = {x["mode"]: x for x in simuler(self.base)["modes"]}
        self.assertEqual([m[k]["cout_net"] for k in ("achat", "credit", "leasing", "renting")],
                         [D("28000.00"), D("28000.00"), D("28000.00"), D("33600.00")])
        self.assertEqual(m["credit"]["mensualite"], D("756.25"))
        self.assertEqual(m["leasing"]["mensualite"], D("562.50"))
        self.assertTrue(m["achat"]["meilleur"])
        self.assertEqual(m["renting"]["ecart"], D("5600.00"))

    def test_tva_non_deductible_et_interets(self):
        from .simulateur import simuler
        p = dict(self.base, tva_deductible=D("50"), taux_credit=D("5"), taux_impot=D("25"))
        m = {x["mode"]: x for x in simuler(p)["modes"]}
        self.assertEqual(m["achat"]["tva_nd"], D("3150.00"))
        self.assertGreater(m["credit"]["interets"], D("0"))
        self.assertEqual(m["achat"]["apres_impot"], D("23362.50"))   # (28 000 + 3 150) × 75 %
