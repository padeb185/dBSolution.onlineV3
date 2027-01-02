"""Autriche, Portugal, Danemark, Suède, Finlande, Irlande, Pologne, Tchéquie, Slovaquie, Hongrie, Slovénie, Croatie, Roumanie, Bulgarie, Estonie, Lettonie, Lituanie, Chypre, Malte : plan comptable, comptes annuels et impôt des sociétés estimé."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .bilan_ue import PAYS, cit_pologne, corporation_tax_ie, dan_slovaquie, detail_resultat_ue, dppo_tcheque, impots_ue, impozit_roumanie, irc, koerperschaftsteuer, pelno_mokestis, porez_na_dobit, presentation_ue, texte_norme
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

    def test_plans_nord(self):
        codes = lambda pays: [compte_national(c, pays)[0]  # noqa: E731
                              for c in ("400000", "440000", "411000", "451000", "612700", "700000", "550200", "570000")]
        self.assertEqual(codes("DK"), ["6190", "7440", "7740", "7680", "2540", "1010", "6482", "6470"])
        self.assertEqual(codes("SE"), ["1510", "2440", "2641", "2611", "5611", "3001", "1932", "1910"])
        self.assertEqual(codes("FI"), ["1701", "2871", "1763", "2939", "7530", "3000", "1912", "1900"])
        self.assertEqual(codes("IE"), ["1100", "2100", "2201", "2200", "7300", "4000", "1202", "1210"])
        self.assertEqual(compte_national("454000", "GB")[1], "National Insurance")         # plan britannique inchangé
        self.assertEqual(compte_national("454000", "IE")[1], "P.R.S.I.")
        self.assertEqual(compte_interne("1931", "SE"), "550100")

    def test_lignes_detaillees(self):
        """Les lignes de détail (niveau 2) font le total de leur poste de niveau 1."""
        for pays in PAYS:
            actif, _p, _r = presentation_ue(_ca(), _ca(), "COMPLET", pays)
            for i, l in enumerate(actif):
                suite = []
                for m in actif[i + 1:]:
                    if m["niveau"] <= l["niveau"]:
                        break
                    suite.append(m)
                if l["niveau"] == 1 and suite:
                    with self.subTest(pays=pays, poste=l["libelle"]):
                        self.assertEqual(sum(m["n"] for m in suite), l["n"])

    def test_impots_nord(self):
        total = lambda pays, annee=2027: impots_ue(_ca(), annee, pays)["total"]  # noqa: E731
        self.assertEqual([total("DK"), total("SE"), total("FI"), total("FI", 2026), total("IE")],
                         [D(7480), D(7004), D(6120), D(6800), D(4250)])
        self.assertEqual(corporation_tax_ie(D(100000), 2027, D(10000))[1], D(13750))          # 90 000 × 12,5 % + 10 000 × 25 %

    def test_plans_centre(self):
        codes = lambda pays: [compte_national(c, pays)[0]  # noqa: E731
                              for c in ("400000", "440000", "411000", "451000", "612700", "700000", "550200", "570000")]
        self.assertEqual(codes("PL"), ["201", "202", "223", "222", "401", "701", "13002", "10000"])
        self.assertEqual(codes("CZ"), ["311", "321", "343", "343", "501", "602", "221002", "211000"])
        self.assertEqual(codes("SK"), codes("CZ"))
        self.assertEqual(codes("HU"), ["311", "454", "466", "467", "511", "911", "3842", "3810"])
        self.assertEqual(compte_national("440000", "SK")[1], "Dodávatelia")

    def test_impots_centre(self):
        self.assertEqual(cit_pologne(D(300000), 2027, D(5000000))[1], D(27000))               # exemple de we-tax.pl
        self.assertEqual(cit_pologne(D(300000), 2027, D(9000000))[1], D(57000))
        self.assertEqual(dppo_tcheque(D(487500), 2026)[1], D(102270))                         # exemple de trendbite.eu
        self.assertEqual(dan_slovaquie(D(12000), 2027, D(80000))[1], D(1200))                 # exemple de smartuctovnik.sk
        self.assertEqual([dan_slovaquie(D(0), 2027, D(r))[1] for r in (50000, 80000, 300000, 600000, 6000000)],
                         [D(340), D(960), D(1920), D(3840), D(11520)])
        self.assertEqual(impots_ue(_ca(), 2027, "SK")["total"], D(7140))                      # 200 000 € de revenus : 21 %
        hongrie = impots_ue(_ca(), 2027, "HU")
        self.assertEqual(hongrie["total"], D(3060))
        self.assertIn("2 200 Ft", hongrie["notes"])

    def test_plans_balkans(self):
        codes = lambda pays: [compte_national(c, pays)[0]  # noqa: E731
                              for c in ("400000", "440000", "411000", "451000", "612700", "700000", "550200", "570000")]
        self.assertEqual(codes("SI"), ["120", "220", "160", "260", "402", "760", "1102", "1000"])
        self.assertEqual(codes("HR"), ["120", "220", "140", "240", "407", "751", "100002", "102000"])
        self.assertEqual(codes("RO"), ["4111", "401", "4426", "4427", "602", "704", "512102", "531100"])
        self.assertEqual(codes("BG"), ["411", "401", "4531", "4532", "601", "703", "50302", "50100"])
        self.assertEqual(compte_interne("1009", "HR"), "580000")
        self.assertEqual(compte_interne("702", "BG"), "700100")

    def test_impots_balkans(self):
        total = lambda pays, annee=2027: impots_ue(_ca(), annee, pays)["total"]  # noqa: E731
        self.assertEqual([total("SI"), total("SI", 2029), total("HR"), total("RO"), total("BG")],
                         [D(7480), D(6460), D(3400), D(2000), D(3400)])
        # exemples de racunovodstvo.hr
        self.assertEqual([porez_na_dobit(D(80000), 2027, r)[1] for r in (D("1000000"), D("1000000.01"))], [D(8000), D(14400)])
        self.assertEqual(impozit_roumanie(D(-5000), 2027, D(400000))[1], D(4000))             # 1 % même en perte (quickconta.ro)
        self.assertEqual(impozit_roumanie(D(100000), 2027, D(600000))[1], D(16000))

    def test_plans_baltes(self):
        codes = lambda pays: [compte_national(c, pays)[0]  # noqa: E731
                              for c in ("400000", "440000", "411000", "451000", "612700", "700000", "550200", "570000")]
        self.assertEqual(codes("EE"), ["1200", "2110", "2311", "2310", "4523", "3000", "1102", "1000"])
        self.assertEqual(codes("LV"), ["2310", "5310", "5721", "5721", "7760", "6110", "2622", "2610"])
        self.assertEqual(codes("LT"), ["2410", "4430", "2441", "4492", "6312", "5001", "2712", "2720"])
        for pays in ("CY", "MT"):
            self.assertEqual(codes(pays), codes("GB"))
        self.assertEqual(compte_national("454000", "MT")[1], "Social Security Contributions")
        self.assertEqual(compte_national("454000", "GB")[1], "National Insurance")

    def test_impots_baltes(self):
        estimation = lambda pays, annee=2027: impots_ue(_ca(), annee, pays)  # noqa: E731
        self.assertEqual([estimation(p)["total"] for p in ("EE", "LV", "LT", "CY", "MT")], [D(0), D(0), D(2380), D(5100), D(11900)])
        self.assertIn("7 480,00 €", estimation("EE")["notes"])                                # 34 000 × 22 %
        self.assertIn("6 800,00 €", estimation("LV")["notes"])                                # 34 000 × 20 %
        self.assertEqual(estimation("CY", 2025)["total"], D(4250))
        self.assertEqual(pelno_mokestis(D(95000), 2026, D(400000))[1], D(16150))              # exemple de tezaurus.lt

    def test_textes(self):
        for pays in PAYS:
            self.assertTrue(str(texte_norme(pays)) and impots_ue(_ca(), 2027, pays)["titre"] and plan_du_pays(pays)["conseil"])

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
                    self.assertEqual(resultats[-1]["n"], D(28000))
                    if pays in ("IE", "CY", "MT"):                       # présentation verticale : actif net = capitaux propres
                        nets = {l["libelle"]: l["n"] for l in passif}
                        self.assertEqual((nets["Net assets"], nets["Capital and reserves"]), (D(25000), D(25000)))
                        continue
                    self.assertEqual(passif[-1]["n"], D(50000))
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
