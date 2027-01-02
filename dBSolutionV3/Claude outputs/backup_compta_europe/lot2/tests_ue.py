"""Autriche et Portugal : plan comptable, comptes annuels et impôt des sociétés estimé."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .bilan_ue import PAYS, detail_resultat_ue, impots_ue, irc, koerperschaftsteuer, presentation_ue
from .plans_comptables import INVERSE_PREFERE, TRESORERIE, compte_interne, compte_national, plan_du_pays


def _ca():
    return {
        "actif": {"immo_incorporelles": D(1000), "mobilier_roulant": D(20000), "stocks": D(5000), "creances_commerciales": D(8000),
                  "creances_plus_un_an": D(700), "autres_creances": D(300), "disponible": D(15000)},
        "passif": {"capital": D(3000), "reserves": D(2000), "resultat_exercice": D(20000), "dettes_commerciales": D(15000),
                   "dettes_impots": D(5000), "dettes_remunerations": D(1000), "dettes_plus_un_an": D(4000)},
        "resultat": {"chiffre_affaires": D(200000), "approvisionnements": D(90000), "services": D(40000), "remunerations": D(30000),
                     "amortissements": D(5000), "charges_financieres": D(1000), "impots": D(6000)},
        "totaux_resultat": {"exercice": D(28000)},
        "detail_resultat": {"621000": {"rubrique": "remunerations", "montant": D(7000), "intitule": ""},
                            "620200": {"rubrique": "remunerations", "montant": D(23000), "intitule": ""},
                            "700000": {"rubrique": "chiffre_affaires", "montant": D(200000), "intitule": ""}}}


class ComptaEuropeTests(SimpleTestCase):
    def test_plans(self):
        self.assertEqual([compte_national(c, "AT")[0] for c in ("400000", "440000", "411000", "451000", "550000", "550100", "570000")],
                         ["2000", "3300", "2500", "3500", "2800", "2801", "2700"])
        self.assertEqual([compte_national(c, "PT")[0] for c in ("400000", "440000", "411000", "451000", "241000", "550000", "570100")],
                         ["211", "221", "2432", "2433", "434", "1200", "1101"])
        self.assertEqual([compte_interne(c, "AT") for c in ("2802", "3300", "7890", "9999")], ["550200", "440000", "610000", None])
        self.assertEqual([compte_interne(c, "PT") for c in ("1201", "221", "6268", "9999")], ["550100", "440000", "610000", None])

    def test_aller_retour(self):
        """Compte national → interne → national : toujours le même compte."""
        for pays in PAYS:
            plan = plan_du_pays(pays)
            for pcmn in plan["comptes"]:
                code = compte_national(pcmn, pays)[0]
                with self.subTest(pays=pays, pcmn=pcmn, code=code):
                    self.assertEqual(compte_national(compte_interne(code, pays), pays)[0], code)
            for code in INVERSE_PREFERE[plan["code"]]:
                self.assertIn(code, [v[0] for v in plan["comptes"].values()])
            self.assertEqual(set(TRESORERIE[pays]), {"55", "57"})

    def test_bilan_equilibre(self):
        for pays in PAYS:
            for schema in ("COMPLET", "ABREGE"):
                actif, passif, resultats = presentation_ue(_ca(), _ca(), schema, pays)
                with self.subTest(pays=pays, schema=schema):
                    self.assertEqual(actif[-1]["n"], D(50000))
                    self.assertEqual(passif[-1]["n"], D(50000))
                    self.assertEqual(resultats[-1]["n"], D(28000))
                    # les postes principaux (niveau 0) du bilan font le total ; les postes de niveau 1 aussi
                    for lignes in (actif, passif):
                        self.assertEqual(sum(l["n"] for l in lignes[:-1] if l["niveau"] == 0), D(50000))
                    groupes = detail_resultat_ue(_ca(), _ca(), pays)
                    self.assertEqual([g["rubrique"]["n"] for g in groupes], [D(200000), D(30000)])

    def test_charges_sociales(self):
        _a, _p, r = presentation_ue(_ca(), _ca(), "COMPLET", "AT")
        self.assertEqual(next(l["n"] for l in r if l["libelle"] == "Soziale Aufwendungen"), D(-7000))
        self.assertEqual(next(l["n"] for l in r if l["libelle"].startswith("Ergebnis vor")), D(34000))

    def test_impots(self):
        self.assertEqual(koerperschaftsteuer(D(100000), 2027)[1], D(23000))
        self.assertEqual(koerperschaftsteuer(D(1200000), 2028)[1], D(278000))      # 230 000 + 24 % de 200 000
        self.assertEqual(koerperschaftsteuer(D(0), 2027)[1], D(500))
        irc_seul = lambda base, annee: sum(m for l, _t, m in irc(base, annee)[0] if l.startswith("IRC"))  # noqa: E731
        self.assertEqual(irc_seul(D(80000), 2026), D(13200))                       # exemple de bestaccount.com.pt
        self.assertEqual(irc_seul(D(80000), 2027), D(12900))
        self.assertEqual(irc_seul(D(50000), 2027), D(7500))                        # exemple de l'OCC
        self.assertEqual(impots_ue(_ca(), 2027, "PT")["total"], D("5610.00"))      # 34 000 × 15 % + 1,5 %
