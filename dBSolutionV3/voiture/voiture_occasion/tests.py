from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from django.test import SimpleTestCase

from .calculs import ajouter_mois, garantie, synthese
from .stats import statistiques

D = Decimal


def _prix(regime, montant, taux, prix_achat):
    """Calcul de prix de voiture_vente.calculs, réduit aux régimes normal et marge (TVA 21 %)."""
    montant, t = D(montant), D(taux) / 100
    if regime == "NORMAL":
        htva = (montant / (1 + t)).quantize(D("0.01"))
        return {"htva": htva, "tva": montant - htva, "tvac": montant}
    if regime == "MARGE":
        marge = montant - D(prix_achat or 0)
        tva = (marge * t / (1 + t)).quantize(D("0.01")) if marge > 0 else D("0")
        return {"htva": montant - tva, "tva": tva, "tvac": montant}
    return {"htva": montant, "tva": D("0"), "tvac": montant}


def _rent(achat="10000", lignes=(), energie="0", annuels="0"):
    return {"acquisition": {"total": D(achat)}, "maintenances": {"lignes": list(lignes)},
            "total_energie": D(energie), "couts_annuels": {"total": D(annuels)}}


def _fiche(**kw):
    base = dict(prix_affiche=D("15000"), regime_tva_prevu="MARGE", garantie_provision=D("200"), garantie_mois=12,
                date_entree=date(2026, 1, 10), statut="EN_VENTE", exemplaire=SimpleNamespace(prix_achat=D("10000")))
    base.update(kw)
    return SimpleNamespace(**base)


def _vente(**kw):
    base = dict(date_vente=date(2026, 3, 1), date_livraison=None, prix_htva=D("14132.23"), prix_tvac=D("15000"),
                montant_tva=D("867.77"), frais_vente_htva=D("100"), garantie_mois=12)
    base.update(kw)
    return SimpleNamespace(**base)


class CalculsOccasionTests(SimpleTestCase):
    def test_ajouter_mois_fin_de_mois(self):
        self.assertEqual(ajouter_mois(date(2026, 1, 31), 1), date(2026, 2, 28))
        self.assertEqual(ajouter_mois(date(2026, 3, 1), 12), date(2027, 3, 1))

    def test_profit_prevu_regime_marge(self):
        lignes = [{"date": date(2026, 1, 20), "total": D("800")}]
        s = synthese(_fiche(), _rent(lignes=lignes), frais=[SimpleNamespace(montant_htva=D("150"))],
                     taux_tva=D("21"), aujourdhui=date(2026, 2, 9), prix=_prix)
        self.assertEqual(s["cout_revient"], D("10950.00"))          # 10 000 + 800 + 150
        self.assertEqual(s["prevu"]["tva"], D("867.77"))             # 5 000 × 21 / 121
        self.assertEqual(s["prevu"]["profit"], D("2982.23"))         # 14 132,23 − 10 950 − 200
        self.assertEqual(s["jours_stock"], 30)
        self.assertEqual(s["garantie"]["etat"], "prevue")
        self.assertFalse(s["vendu"])

    def test_profit_prevu_regime_normal(self):
        s = synthese(_fiche(regime_tva_prevu="NORMAL", prix_affiche=D("12100"), garantie_provision=D("0")),
                     _rent(achat="8000"), taux_tva=D("21"), aujourdhui=date(2026, 2, 9), prix=_prix)
        self.assertEqual(s["prevu"]["prix_htva"], D("10000.00"))
        self.assertEqual(s["prevu"]["profit"], D("2000.00"))
        self.assertEqual(s["prevu"]["marge_pct"], D("20.0"))

    def test_sans_prix_affiche(self):
        s = synthese(_fiche(prix_affiche=None), _rent(), taux_tva=D("21"), aujourdhui=date(2026, 2, 9), prix=_prix)
        self.assertIsNone(s["prevu"])
        self.assertIsNone(s["profit"])

    def test_profit_reel_et_garantie(self):
        lignes = [{"date": date(2026, 1, 20), "total": D("800")},       # remise en état
                  {"date": date(2026, 4, 2), "total": D("300")}]        # après la vente : garantie
        s = synthese(_fiche(), _rent(lignes=lignes), vente=_vente(), taux_tva=D("21"),
                     aujourdhui=date(2026, 6, 1), prix=_prix)
        self.assertEqual(s["remise_en_etat"], D("800.00"))
        self.assertEqual(s["reel"]["garantie"], D("300.00"))
        self.assertEqual(s["reel"]["profit"], D("2932.23"))          # 14 132,23 − 10 800 − 100 − 300
        self.assertEqual(s["profit"], s["reel"]["profit"])
        self.assertEqual(s["jours_stock"], 50)                       # 10/01 → 01/03
        self.assertEqual(s["garantie"]["etat"], "en_cours")
        self.assertEqual(s["garantie"]["fin"], date(2027, 3, 1))

    def test_garantie_expiree_et_aucune(self):
        self.assertEqual(garantie(6, date(2025, 1, 1), date(2026, 1, 1), vendu=True)["etat"], "expiree")
        self.assertEqual(garantie(None, date(2025, 1, 1), date(2026, 1, 1), vendu=True)["etat"], "aucune")


class StatsOccasionTests(SimpleTestCase):
    def _lignes(self):
        vendu = synthese(_fiche(), _rent(), vente=_vente(), taux_tva=D("21"), aujourdhui=date(2026, 6, 1), prix=_prix)
        stock = synthese(_fiche(), _rent(achat="12000"), taux_tva=D("21"), aujourdhui=date(2026, 6, 1), prix=_prix)
        retire = synthese(_fiche(statut="RETIRE"), _rent(), taux_tva=D("21"), aujourdhui=date(2026, 6, 1), prix=_prix)
        return [
            {"fiche": _fiche(), "s": vendu, "marque": "BMW", "vendeur": "Ana", "vendeur_id": 1},
            {"fiche": _fiche(), "s": stock, "marque": "Audi", "vendeur": "Ben", "vendeur_id": 2},
            {"fiche": _fiche(statut="RETIRE"), "s": retire, "marque": "Audi", "vendeur": "", "vendeur_id": None},
        ]

    def test_totaux_stock_et_vendeurs(self):
        s = statistiques(self._lignes())
        self.assertEqual(s["totaux"]["nb"], 1)
        self.assertEqual(s["totaux"]["profit"], D("4032.23"))        # 14 132,23 − 10 000 − 100
        self.assertEqual((s["stock"]["nb"], s["stock"]["retires"]), (1, 1))
        self.assertEqual(s["stock"]["cout"], D("12000.00"))
        self.assertEqual([v["libelle"] for v in s["par_vendeur"]], ["Ana", "Ben"])
        self.assertEqual(s["par_vendeur"][1]["stock_nb"], 1)
        self.assertEqual(s["garanties"]["en_cours"], 1)

    def test_filtre_annee_et_vendeur(self):
        self.assertEqual(statistiques(self._lignes(), annee=2025)["totaux"]["nb"], 0)
        par_mois = statistiques(self._lignes(), annee=2026)["periodes"]
        self.assertEqual(len(par_mois), 12)
        self.assertEqual(par_mois[2]["nb"], 1)                        # mars
        s = statistiques(self._lignes(), vendeur_id=2)
        self.assertEqual((s["totaux"]["nb"], s["stock"]["nb"]), (0, 1))
