"""Luxembourg : PCN, déclaration TVA, comptes annuels, IRC / fonds pour l'emploi / ICC, FAIA 2.01."""
import xml.etree.ElementTree as ET
from datetime import date
from decimal import Decimal as D
from types import SimpleNamespace

from django.test import SimpleTestCase

from .bilan_lu import icc, impots_lu, irc, presentation_lu
from .faia import NAMESPACE, contenu
from .plans_comptables import compte_interne, compte_national, plan_du_pays


def _ca(actif=None, passif=None, resultat=None, detail=None, exercice=D("0")):
    return {"actif": actif or {}, "passif": passif or {}, "resultat": resultat or {},
            "totaux_resultat": {"exercice": exercice}, "detail_resultat": detail or {}}


class PcnTests(SimpleTestCase):
    def test_plan(self):
        self.assertEqual(plan_du_pays("LU")["code"], "PCN")
        self.assertEqual(compte_national("400000", "LU"), ("4011", "Clients"))
        self.assertEqual(compte_national("440000", "LU")[0], "44111")
        self.assertEqual(compte_national("700100", "LU")[0], "7061")
        self.assertEqual(compte_national("612700", "LU")[0], "6036")
        self.assertEqual(compte_national("670000", "LU")[0], "6711")

    def test_tresorerie(self):
        self.assertEqual(compte_national("550000", "LU")[0], "513100")
        self.assertEqual(compte_national("550200", "LU")[0], "513102")
        self.assertEqual(compte_national("570100", "LU")[0], "51601")
        self.assertEqual(compte_interne("513102", "LU"), "550200")
        self.assertEqual(compte_interne("51601", "LU"), "570100")
        self.assertEqual(compte_interne("6211", "LU"), "620200")
        self.assertEqual(compte_interne("4011", "LU"), "400000")


class TvaTests(SimpleTestCase):
    def test_formulaire(self):
        from facture.tva import FORMULAIRES_TVA
        f = FORMULAIRES_TVA["LU"]
        self.assertEqual({t: c[0] for t, c in f["taux"].items()}, {17: "701", 14: "703", 8: "705", 3: "031"})
        self.assertEqual(f["cases"]["a_payer"][0], "105")
        self.assertEqual(f["total"][0], "012")


class ImpotsTests(SimpleTestCase):
    def test_irc(self):
        self.assertEqual(irc(D("100000")), D("14000.00"))
        self.assertEqual(irc(D("180000")), D("26000.00"))      # 24 500 + 30 % × 5 000
        self.assertEqual(irc(D("250000")), D("40000.00"))
        self.assertEqual(irc(D("-1")), D("0.00"))

    def test_icc(self):
        # (100 000 − 17 500) × 3 % × 225 %
        self.assertEqual(icc(D("100000")), D("5568.75"))
        self.assertEqual(icc(D("10000")), D("0.00"))

    def test_total(self):
        ca = _ca(resultat={"chiffre_affaires": D("100000")}, exercice=D("100000"))
        r = impots_lu(ca)
        self.assertEqual(r["fonds_emploi"], D("980.00"))
        self.assertEqual(r["total"], D("14000.00") + D("980.00") + D("5568.75"))


class ComptesAnnuelsTests(SimpleTestCase):
    def test_equilibre(self):
        ca = _ca(actif={"mobilier_roulant": D("20000"), "disponible": D("5000"), "creances_commerciales": D("3000"),
                        "creances_plus_un_an": D("1000")},
                 passif={"capital": D("12000"), "resultat_exercice": D("5000"), "dettes_commerciales": D("4000"),
                         "dettes_plus_un_an": D("8000")},
                 resultat={"chiffre_affaires": D("60000"), "services": D("15000"), "remunerations": D("40000")},
                 detail={"620200": {"rubrique": "remunerations", "montant": D("33000")},
                         "621000": {"rubrique": "remunerations", "montant": D("7000")}},
                 exercice=D("5000"))
        actif, passif, pp = presentation_lu(ca, _ca(), "COMPLET")
        val = lambda lignes, lib: next(l["n"] for l in lignes if l["libelle"] == lib)  # noqa: E731
        self.assertEqual(val(actif, "Total du bilan (actif)"), D("29000"))
        self.assertEqual(val(passif, "Total du bilan (passif)"), D("29000"))
        self.assertEqual(val(pp, "Charges sociales"), D("7000"))
        self.assertEqual(val(pp, "Résultat après impôts sur le résultat"), D("5000"))
        _, passif_abr, pp_abr = presentation_lu(ca, _ca(), "ABREGE")
        self.assertEqual(val(pp_abr, "Résultat brut"), D("45000"))
        self.assertEqual([l["n"] for l in passif_abr if l["code"] in ("C.a)", "C.b)")], [D("4000"), D("8000")])


class FaiaTests(SimpleTestCase):
    def test_structure(self):
        societe = SimpleNamespace(pk=1, nom="Garage Lux Sàrl", numero_tva="LU12345678", adresse=None)
        E = [
            {"journal": "VEN", "date": date(2026, 4, 3), "piece": "F7", "compte": "4011", "compte_pcmn": "400000",
             "intitule": "Clients", "libelle": "Facture F7", "debit": D("117"), "credit": D("0")},
            {"journal": "VEN", "date": date(2026, 4, 3), "piece": "F7", "compte": "7033", "compte_pcmn": "700200",
             "intitule": "Prestations", "libelle": "Facture F7", "debit": D("0"), "credit": D("100")},
            {"journal": "VEN", "date": date(2026, 4, 3), "piece": "F7", "compte": "461411", "compte_pcmn": "451000",
             "intitule": "TVA en aval", "libelle": "Facture F7", "debit": D("0"), "credit": D("17")},
        ]
        x = ET.fromstring(contenu(societe, E, 2026, aujourdhui=date(2026, 12, 13)).encode())
        ns = {"f": NAMESPACE}
        self.assertEqual(x.find("f:Header/f:AuditFileVersion", ns).text, "2.01")
        self.assertEqual(x.find("f:Header/f:AuditFileCountry", ns).text, "LU")
        comptes = {a.find("f:AccountID", ns).text: (a.find("f:AccountType", ns).text,
                                                    a.find("f:ClosingCreditBalance", ns).text)
                   for a in x.findall("f:MasterFiles/f:GeneralLedgerAccounts/f:Account", ns)}
        self.assertEqual(comptes["7033"], ("Income", "100.00"))
        self.assertEqual(comptes["4011"][0], "Balance")
        g = x.find("f:GeneralLedgerEntries", ns)
        self.assertEqual(g.find("f:NumberOfEntries", ns).text, "1")
        self.assertEqual(g.find("f:TotalDebit", ns).text, "117.00")
        self.assertEqual(g.find("f:TotalCredit", ns).text, "117.00")
        lignes = g.findall("f:Journal/f:Transaction/f:Line", ns)
        self.assertEqual([l[-1].tag.split("}")[1] for l in lignes], ["DebitAmount", "CreditAmount", "CreditAmount"])
