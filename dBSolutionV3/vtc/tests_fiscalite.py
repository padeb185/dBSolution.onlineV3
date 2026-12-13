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
