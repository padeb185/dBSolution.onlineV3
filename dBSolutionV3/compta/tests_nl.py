"""Pays-Bas : jaarrekening, vennootschapsbelasting, auto van de zaak (bijtelling, btw privégebruik), XAF 3.2."""
import xml.etree.ElementTree as ET
from datetime import date
from decimal import Decimal as D
from types import SimpleNamespace

from django.test import SimpleTestCase

from .auto_nl import bijtelling_mois, btw_taux, regle_bijtelling
from .bilan_nl import presentation_nl, vennootschapsbelasting
from .xaf import NAMESPACE, contenu


def _ca(actif=None, passif=None, resultat=None, detail=None, exercice=D("0")):
    return {"actif": actif or {}, "passif": passif or {}, "resultat": resultat or {},
            "totaux_resultat": {"exercice": exercice}, "detail_resultat": detail or {}}


class VennootschapsbelastingTests(SimpleTestCase):
    def test_tranches_2026(self):
        self.assertEqual(vennootschapsbelasting(D("100000"))[0], D("19000.00"))
        # 19 % × 200 000 + 25,8 % × 60 000
        self.assertEqual(vennootschapsbelasting(D("260000")), (D("53480.00"), D("38000.00"), D("15480.00")))
        self.assertEqual(vennootschapsbelasting(D("-5"))[0], D("0.00"))


class BijtellingTests(SimpleTestCase):
    def test_thermique_22(self):
        self.assertEqual(regle_bijtelling(False, date(2020, 1, 1), 2026, 6), (D("22"), None))

    def test_electrique_det_2026(self):
        self.assertEqual(regle_bijtelling(True, date(2026, 3, 7), 2026, 5), (D("18"), D("30000")))
        # 30 000 × 18 % + 10 000 × 22 % = 7 600 € par an
        self.assertEqual(round(bijtelling_mois(D("40000"), True, date(2026, 3, 7), 2026, 5), 2), D("633.33"))

    def test_periode_60_mois(self):
        # DET 2022 : 16 % jusqu'à 35 000 € pendant 60 mois
        self.assertEqual(regle_bijtelling(True, date(2022, 6, 15), 2026, 12), (D("16"), D("35000")))
        # DET mars 2021 : période du 01/04/2021 au 31/03/2026, puis règles 2026
        self.assertEqual(regle_bijtelling(True, date(2021, 3, 10), 2026, 3), (D("12"), D("40000")))
        self.assertEqual(regle_bijtelling(True, date(2021, 3, 10), 2026, 4), (D("18"), D("30000")))

    def test_sans_reduction_2028(self):
        self.assertEqual(regle_bijtelling(True, date(2028, 2, 1), 2028, 6), (D("22"), None))


class BtwPrivegebruikTests(SimpleTestCase):
    def test_taux(self):
        self.assertEqual(btw_taux(2026, date(2022, 5, 1)), D("2.7"))
        self.assertEqual(btw_taux(2026, date(2021, 5, 1)), D("1.5"))
        self.assertEqual(btw_taux(2026, None), D("2.7"))


class JaarrekeningTests(SimpleTestCase):
    def test_equilibre_et_bruto(self):
        ca = _ca(actif={"mobilier_roulant": D("20000"), "disponible": D("5000"), "creances_commerciales": D("3000")},
                 passif={"capital": D("18000"), "resultat_exercice": D("4000"), "dettes_commerciales": D("6000")},
                 resultat={"chiffre_affaires": D("50000"), "approvisionnements": D("10000"), "services": D("6000"),
                           "remunerations": D("30000")},
                 detail={"620200": {"rubrique": "remunerations", "montant": D("24000")},
                         "621000": {"rubrique": "remunerations", "montant": D("6000")}},
                 exercice=D("4000"))
        activa, passiva, wv = presentation_nl(ca, _ca(), "COMPLET")
        tot = lambda lignes, lib: next(l["n"] for l in lignes if l["libelle"] == lib)  # noqa: E731
        self.assertEqual(tot(activa, "Totaal activa"), D("28000"))
        self.assertEqual(tot(passiva, "Totaal passiva"), D("28000"))
        self.assertEqual(tot(wv, "Lonen"), D("24000"))
        self.assertEqual(tot(wv, "Sociale lasten"), D("6000"))
        self.assertEqual(tot(wv, "Bedrijfsresultaat"), D("4000"))
        _, _, wv_klein = presentation_nl(ca, _ca(), "ABREGE")
        self.assertEqual(tot(wv_klein, "Bruto-bedrijfsresultaat (art. 2:397 lid 3 BW)"), D("34000"))


class XafTests(SimpleTestCase):
    def test_structure(self):
        societe = SimpleNamespace(pk=1, nom="Garage & Co BV", numero_tva="NL123456789B01")
        E = [
            {"journal": "VEN", "date": date(2026, 3, 2), "piece": "F1", "compte": "1300", "compte_pcmn": "400000",
             "intitule": "Debiteuren", "libelle": "Factuur F1", "debit": D("121"), "credit": D("0")},
            {"journal": "VEN", "date": date(2026, 3, 2), "piece": "F1", "compte": "8000", "compte_pcmn": "700000",
             "intitule": "Omzet", "libelle": "Factuur F1", "debit": D("0"), "credit": D("100")},
            {"journal": "VEN", "date": date(2026, 3, 2), "piece": "F1", "compte": "1500", "compte_pcmn": "451000",
             "intitule": "Af te dragen btw", "libelle": "Factuur F1", "debit": D("0"), "credit": D("21")},
            {"journal": "VEN", "date": date(2025, 12, 31), "piece": "X", "compte": "1300", "compte_pcmn": "400000",
             "intitule": "Debiteuren", "libelle": "hors exercice", "debit": D("5"), "credit": D("0")},
        ]
        racine = ET.fromstring(contenu(societe, E, 2026, aujourdhui=date(2026, 12, 13)).encode())
        ns = {"x": NAMESPACE}
        self.assertEqual(racine.tag, f"{{{NAMESPACE}}}auditfile")
        self.assertEqual(racine.find("x:header/x:fiscalYear", ns).text, "2026")
        comptes = {a.find("x:accID", ns).text: a.find("x:accTp", ns).text
                   for a in racine.findall("x:company/x:generalLedger/x:ledgerAccount", ns)}
        self.assertEqual(comptes, {"1300": "B", "1500": "B", "8000": "P"})
        self.assertEqual(len(racine.findall("x:company/x:periods/x:period", ns)), 12)
        tr = racine.find("x:company/x:transactions", ns)
        self.assertEqual(tr.find("x:linesCount", ns).text, "3")
        self.assertEqual(tr.find("x:totalDebit", ns).text, "121.00")
        self.assertEqual(tr.find("x:totalCredit", ns).text, "121.00")
        self.assertEqual(tr.find("x:journal/x:jrnTp", ns).text, "S")
        lignes = tr.findall("x:journal/x:transaction/x:trLine", ns)
        self.assertEqual([l.find("x:amntTp", ns).text for l in lignes], ["D", "C", "C"])
        self.assertEqual(racine.find("x:company/x:companyName", ns).text, "Garage & Co BV")
