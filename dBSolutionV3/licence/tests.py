import hashlib
import hmac
import time
from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from django.template.loader import render_to_string
from django.test import SimpleTestCase, override_settings
from django.utils import translation

from . import etat as E
from .middleware import chemin_permis
from .prix import centimes, detail_prix, regime_tva
from .stripe_api import aplatir, verifier_signature


def tarif(**kw):
    d = dict(prix_base_mensuel=Decimal("29"), prix_utilisateur_mensuel=Decimal("9.5"),
             prix_module_mensuel=Decimal("5"), prix_par_module={"comptabilite": 15}, remise_annuelle=Decimal("10"),
             devise="EUR", jours_grace=14)
    d.update(kw)
    return SimpleNamespace(**d)


class PrixTests(SimpleTestCase):
    def test_mensuel_et_annuel(self):
        d = detail_prix(tarif(), 3, ["location", "comptabilite"])
        # 29 + 3 × 9,50 + 5 (location) + 15 (comptabilité, prix particulier) = 77,50
        self.assertEqual(d["mensuel"], Decimal("77.50"))
        self.assertEqual(d["annuel"], Decimal("837.00"))          # 77,50 × 12 × 0,90
        self.assertEqual(d["montant"], Decimal("77.50"))
        self.assertEqual([l[0] for l in d["lignes"]], ["base", "utilisateurs", "module:location", "module:comptabilite"])

    def test_periode_annuelle_et_module_gratuit(self):
        d = detail_prix(tarif(prix_module_mensuel=0, prix_par_module={}), 0, ["location"], "annuelle")
        self.assertEqual(d["montant"], d["annuel"])
        self.assertEqual(len(d["lignes"]), 1)                       # pas d'utilisateur, module à 0 : non listé

    def test_centimes(self):
        self.assertEqual(centimes(Decimal("77.505")), 7751)
        self.assertEqual(centimes("9.5"), 950)


@override_settings(LICENCE_PAYS_VENDEUR="BE")
class TvaTests(SimpleTestCase):
    def test_regimes(self):
        self.assertEqual(regime_tva("BE", "BE0123456789")[0], Decimal("21"))
        taux, mention = regime_tva("FR", "FR12345678901")
        self.assertEqual(taux, Decimal("0"))
        self.assertIn("196", str(mention))
        # Non assujetti d'un autre pays de l'UE : TVA du pays du client (France 20 %)
        self.assertEqual(regime_tva("FR", "")[0], Decimal("20"))
        self.assertEqual(regime_tva("US", "")[0], Decimal("0"))
        self.assertEqual(regime_tva("CH", "CHE123")[0], Decimal("0"))


class EtatTests(SimpleTestCase):
    J = date(2026, 6, 15)

    def test_libre_et_sans_date(self):
        self.assertEqual(E.calculer(False, None, aujourd_hui=self.J).code, E.LIBRE)
        self.assertEqual(E.calculer(True, None, aujourd_hui=self.J).code, E.SANS_DATE)
        self.assertFalse(E.calculer(True, None, aujourd_hui=self.J).lecture_seule)

    def test_cycle(self):
        fin = date(2026, 6, 10)
        self.assertEqual(E.calculer(True, date(2026, 6, 15), aujourd_hui=self.J).code, E.ACTIVE)
        self.assertEqual(E.calculer(True, date(2026, 6, 20), en_essai=True, aujourd_hui=self.J).code, E.ESSAI)
        g = E.calculer(True, fin, jours_grace=14, aujourd_hui=self.J)
        self.assertEqual((g.code, g.fin_grace, g.jours_restants), (E.GRACE, date(2026, 6, 24), -5))
        self.assertEqual(E.calculer(True, fin, jours_grace=5, aujourd_hui=self.J).code, E.GRACE)
        self.assertEqual(E.calculer(True, fin, jours_grace=4, aujourd_hui=self.J).code, E.LECTURE_SEULE)
        self.assertTrue(E.calculer(True, fin, jours_grace=0, aujourd_hui=self.J).lecture_seule)


class StripeTests(SimpleTestCase):
    def test_aplatir(self):
        self.assertEqual(aplatir({"a": {"b": 1}, "l": ["x", {"y": True}], "n": None}),
                         [("a[b]", "1"), ("l[0]", "x"), ("l[1][y]", "true")])

    def test_signature(self):
        secret, corps, t = "whsec_test", b'{"id":"evt_1"}', int(time.time())
        sig = hmac.new(secret.encode(), f"{t}.".encode() + corps, hashlib.sha256).hexdigest()
        self.assertTrue(verifier_signature(corps, f"t={t},v1={sig}", secret))
        self.assertFalse(verifier_signature(corps, f"t={t},v1={sig}", "autre"))
        self.assertFalse(verifier_signature(corps + b" ", f"t={t},v1={sig}", secret))
        self.assertFalse(verifier_signature(corps, f"t={t - 1000},v1={sig}", secret))
        self.assertFalse(verifier_signature(corps, "", secret))


class MiddlewareEtBandeauTests(SimpleTestCase):
    def test_chemins_permis(self):
        self.assertTrue(chemin_permis("/tenant/x/fr/licence/payer/"))
        self.assertTrue(chemin_permis("/api/stripe/webhook/"))
        self.assertFalse(chemin_permis("/tenant/x/fr/voiture/exemplaires/ajouter/"))

    def _bandeau(self, e, role="direction"):
        req = SimpleNamespace(user=SimpleNamespace(is_superuser=False, role=role))
        with translation.override("fr"):
            return render_to_string("licence/_bandeau.html", {"licence_tenant": e, "request": req})

    def test_bandeau(self):
        self.assertNotIn("lecture seule", self._bandeau(E.calculer(True, date(2030, 1, 1))))
        self.assertIn("lecture seule", self._bandeau(E.calculer(True, date(2020, 1, 1), jours_grace=0)))
        self.assertIn("régularisez", self._bandeau(E.EtatLicence(E.GRACE, date(2026, 1, 1), date(2026, 1, 15), -3)))
        self.assertEqual(self._bandeau(E.EtatLicence(E.LIBRE)).strip(), "")


class PrixPersonnaliseTests(SimpleTestCase):
    def test_prix_convenu(self):
        d = detail_prix(tarif(), 3, ["location"], "annuelle", Decimal("50"))
        self.assertEqual((d["mensuel"], d["annuel"], d["montant"]), (Decimal("50.00"), Decimal("540.00"), Decimal("540.00")))
        self.assertTrue(d["personnalise"])
        self.assertEqual(len(d["lignes"]), 1)


class ContratFournitureTests(SimpleTestCase):
    """Contrat type (CGV) : variables, mise en forme sûre, empreinte, modèle complet."""

    def _contrat(self):
        from datetime import date
        from .contrat_texte import TEXTE_DEFAUT
        from .models import ContratFourniture
        return ContratFourniture(version="1.0", date_vigueur=date(2027, 1, 1), contenu=TEXTE_DEFAUT,
                                 fournisseur_nom="dBSolution", fournisseur_forme="SRL", tribunal="Liège")

    def test_variables_remplacees(self):
        from unittest import mock
        from . import contrat as C
        from .models import TarifLicence
        with mock.patch.object(TarifLicence, "courant", classmethod(lambda cls: TarifLicence(jours_grace=14))):
            texte = C.texte_final(self._contrat())
        self.assertNotIn("{{", texte)
        self.assertIn("dBSolution SRL", texte)
        self.assertIn("tribunaux de l'entreprise de Liège", texte)
        self.assertIn("pendant 14 jours", texte)
        self.assertIn("…………", texte)              # client et BCE non renseignés

    def test_mise_en_forme_sure(self):
        from . import contrat as C
        h = C.en_html("# Titre\n\n## Article 1\nTexte **gras** <script>x</script>\n- un\n- deux")
        self.assertIn("<h1>Titre</h1>", h)
        self.assertIn("<strong>gras</strong>", h)
        self.assertIn("&lt;script&gt;", h)
        self.assertIn("<li>deux</li>", h)

    def test_clauses_essentielles(self):
        from .contrat_texte import TEXTE_DEFAUT
        for mot in ("faute grave", "loi du 2 août 2002", "article 28 du RGPD", "droit belge", "lecture seule",
                    "résilier le Contrat sans frais", "douze mois"):
            self.assertIn(mot, TEXTE_DEFAUT)

    def test_empreinte(self):
        from . import contrat as C
        self.assertEqual(len(C.empreinte("abc")), 64)
        self.assertNotEqual(C.empreinte("abc"), C.empreinte("abd"))


# ------------------------------------------------------------------ libre-service et réglages Stripe
from unittest import mock


class ChiffrementTests(SimpleTestCase):
    def test_aller_retour_et_alteration(self):
        from .chiffrement import chiffrer, dechiffrer, masquer
        j = chiffrer("sk_test_abcdef123456")
        self.assertNotIn("abcdef", j)
        self.assertEqual(dechiffrer(j), "sk_test_abcdef123456")
        self.assertNotEqual(chiffrer("sk_test_abcdef123456"), j)          # nonce aléatoire
        altere = j[:-4] + ("AAAA" if not j.endswith("AAAA") else "BBBB")
        self.assertEqual(dechiffrer(altere), "")
        self.assertEqual(dechiffrer(""), "")
        self.assertEqual(masquer("sk_live_51HxyzAbCd"), "sk_live_…AbCd")

    def test_autre_secret_key(self):
        from .chiffrement import chiffrer, dechiffrer
        j = chiffrer("whsec_123")
        with override_settings(SECRET_KEY="une-autre-cle"):
            self.assertEqual(dechiffrer(j), "")


class ReglagesTests(SimpleTestCase):
    @override_settings(STRIPE_SECRET_KEY="sk_test_env", STRIPE_WEBHOOK_SECRET="whsec_env", LICENCE_PAYS_VENDEUR="BE")
    def test_repli_sur_env_puis_admin(self):
        from . import reglages
        from .chiffrement import chiffrer
        with mock.patch("licence.models.ReglagesStripe.courant", return_value=None):
            self.assertEqual(reglages.cle_secrete(), "sk_test_env")
            self.assertEqual(reglages.source(), "env")
            self.assertEqual(reglages.moyens_paiement(), ["card", "sepa_debit"])
        r = SimpleNamespace(mode="production", cle_test=chiffrer("sk_test_admin"), cle_production=chiffrer("sk_live_admin"),
                            webhook_test="", webhook_production=chiffrer("whsec_prod"), pays_vendeur="FR",
                            carte=True, sepa=False)
        with mock.patch("licence.models.ReglagesStripe.courant", return_value=r):
            self.assertEqual(reglages.cle_secrete(), "sk_live_admin")
            self.assertEqual(reglages.secret_webhook(), "whsec_prod")
            self.assertEqual(reglages.pays_vendeur(), "FR")
            self.assertEqual(reglages.moyens_paiement(), ["card"])
            r.mode = "test"
            self.assertEqual(reglages.cle_secrete(), "sk_test_admin")
            self.assertEqual(reglages.secret_webhook(), "whsec_env")      # pas de secret test saisi : .env


class LibreServiceTests(SimpleTestCase):
    def test_dependances(self):
        from .configuration import avec_dependances
        self.assertEqual(set(avec_dependances(["paie"])), {"paie", "comptabilite"})
        self.assertIn("finances_vehicules", avec_dependances(["revente"]))
        self.assertEqual(avec_dependances(["inconnu"]), [])

    def test_validation(self):
        from .configuration import valider
        t = tarif(utilisateurs_max_libre_service=20)
        with mock.patch("licence.configuration.nb_utilisateurs_actifs", return_value=4):
            conf, err = valider(None, {"utilisateurs": "5", "modules": ["paie"], "periode": "annuelle"}, t)
            self.assertEqual(err, [])
            self.assertEqual(conf["utilisateurs"], 5)
            self.assertEqual(set(conf["modules"]), {"paie", "comptabilite"})
            _c, err = valider(None, {"utilisateurs": "3", "modules": [], "periode": "mensuelle"}, t)
            self.assertTrue(err)                                            # sous le nombre de comptes actifs
            _c, err = valider(None, {"utilisateurs": "21", "modules": [], "periode": "mensuelle"}, t)
            self.assertTrue(err)                                            # au-delà du maximum
            _c, err = valider(None, {"utilisateurs": "5", "modules": [], "periode": "hebdo"}, t)
            self.assertTrue(err)

    def test_refus(self):
        from .configuration import refus_libre_service
        lic = SimpleNamespace(prix_mensuel_personnalise=None, libre_service_bloque=False)
        with mock.patch("licence.stripe_api.configure", return_value=True):
            self.assertIsNone(refus_libre_service(None, lic, tarif(libre_service=True)))
            self.assertIsNone(refus_libre_service(None, None, tarif(libre_service=True)))
            self.assertIsNotNone(refus_libre_service(None, lic, tarif(libre_service=False)))
            lic.libre_service_bloque = True
            self.assertIsNotNone(refus_libre_service(None, lic, tarif(libre_service=True)))
            lic.libre_service_bloque, lic.prix_mensuel_personnalise = False, Decimal("99")
            self.assertIsNotNone(refus_libre_service(None, lic, tarif(libre_service=True)))
        with mock.patch("licence.stripe_api.configure", return_value=False):
            self.assertIsNotNone(refus_libre_service(None, None, tarif(libre_service=True)))

    def test_prix_simule(self):
        from .configuration import prix
        p = prix({"utilisateurs": 4, "modules": ["comptabilite", "paie"], "periode": "annuelle"}, tarif())
        # 29 + 4 × 9,5 + 15 + 5 = 87 / mois ; annuel = 87 × 12 × 0,9
        self.assertEqual(p["mensuel"], Decimal("87.00"))
        self.assertEqual(p["montant"], Decimal("939.60"))

    def test_commande_appliquee_au_paiement(self):
        from .services import _appliquer_commande
        lic = SimpleNamespace(commande_en_attente={"id": "abc", "utilisateurs": 6, "modules": ["stock"], "periode": "annuelle"},
                              societe=SimpleNamespace(pk=1), periode="mensuelle")
        with mock.patch("licence.configuration.appliquer_a_la_societe") as appliquer:
            self.assertFalse(_appliquer_commande(lic, {"metadata": {"commande": "autre"}}))
            appliquer.assert_not_called()
            self.assertTrue(_appliquer_commande(lic, {"metadata": {"commande": "abc"}}))
            appliquer.assert_called_once()
        self.assertEqual(lic.periode, "annuelle")
        self.assertIsNone(lic.commande_en_attente)

    def test_abonnement_refuse_remet_la_societe(self):
        from . import services, stripe_api
        societe = SimpleNamespace(pk=1, max_utilisateurs=3, modules=["stock"])
        lic = SimpleNamespace(societe=societe, periode="mensuelle", stripe_abonnement="sub_1")
        with mock.patch("licence.configuration.appliquer_a_la_societe") as appliquer, \
                mock.patch.object(services, "synchroniser_abonnement", side_effect=stripe_api.ErreurStripe("refus")), \
                mock.patch("societe.models.Societe.objects") as objets:
            with self.assertRaises(stripe_api.ErreurStripe):
                services.modifier_abonnement(lic, {"utilisateurs": 8, "modules": ["stock", "paie"], "periode": "annuelle"})
            appliquer.assert_called_once()
            objets.filter.return_value.update.assert_called_once_with(max_utilisateurs=3, modules=["stock"])
        self.assertEqual(lic.periode, "mensuelle")

    def test_urls_et_gabarits(self):
        from django.template.loader import get_template
        from django.urls import reverse
        self.assertTrue(reverse("licence:configurer").endswith("/configurer/"))
        self.assertTrue(reverse("licence:admin_stripe").endswith("/admin/stripe/"))
        for t in ("licence/configurer.html", "licence/admin/stripe.html", "licence/admin/tarif.html",
                  "licence/admin/liste.html", "licence/page.html", "licence/admin/societe.html"):
            get_template(t)


class TarifSocieteTests(SimpleTestCase):
    def _ts(self, **kw):
        d = dict(prix_base_mensuel=None, prix_utilisateur_mensuel=None, prix_module_mensuel=None, prix_par_module={},
                 remise_annuelle=None, remise_pourcentage=Decimal("0"))
        d.update(kw)
        return SimpleNamespace(**d)

    def test_fusion(self):
        from .prix import fusionner
        g = tarif()
        t = fusionner(g, self._ts(prix_utilisateur_mensuel=Decimal("8"), prix_par_module={"paie": "0"}))
        self.assertEqual(t.prix_base_mensuel, Decimal("29"))
        self.assertEqual(t.prix_utilisateur_mensuel, Decimal("8"))
        self.assertEqual(t.prix_par_module, {"comptabilite": 15, "paie": "0"})   # particuliers généraux conservés
        t = fusionner(g, self._ts(prix_module_mensuel=Decimal("3")))
        self.assertEqual(t.prix_par_module, {})                                   # prix module société : remplace tout
        self.assertEqual(t.remise_annuelle, Decimal("10"))

    def test_remise_commerciale(self):
        from .prix import fusionner
        t = fusionner(tarif(), self._ts(prix_utilisateur_mensuel=Decimal("8"), remise_pourcentage=Decimal("15")))
        d = detail_prix(t, 5, ["stock", "comptabilite", "paie"], "annuelle")
        # 29 + 5 × 8 + 5 + 15 + 5 = 94 ; −15 % = 79,90 ; annuel 79,90 × 12 × 0,9 = 862,92
        self.assertEqual(d["lignes"][-1][0], "remise")
        self.assertEqual(d["mensuel"], Decimal("79.90"))
        self.assertEqual(d["montant"], Decimal("862.92"))
        self.assertTrue(d["particulier"])

    def test_lignes_stripe_avec_remise(self):
        from . import services
        from .prix import fusionner
        t = fusionner(tarif(), self._ts(remise_pourcentage=Decimal("10")))
        with mock.patch.object(services, "tarif_pour", return_value=t), \
                mock.patch.object(services, "produit", side_effect=lambda c: f"prod_{c}"):
            lignes, detail = services.lignes_abonnement(None, "mensuelle", {"utilisateurs": 2, "modules": ["stock"]})
        total = sum(l["price_data"]["unit_amount"] * l["quantity"] for l in lignes)
        self.assertEqual(total, centimes(detail["mensuel"]))       # 29 + 19 + 5 = 53 ; −10 % = 47,70
        self.assertEqual(total, 4770)

    def test_validite(self):
        from datetime import date as d
        from .models import TarifSociete
        ts = TarifSociete(actif=True, valable_jusqu_au=d(2026, 12, 31))
        self.assertTrue(ts.en_vigueur(d(2026, 12, 31)))
        self.assertFalse(ts.en_vigueur(d(2027, 1, 1)))
        ts.actif = False
        self.assertFalse(ts.en_vigueur(d(2026, 1, 1)))


class PdfLicenceTests(SimpleTestCase):
    def test_titres_facture(self):
        from .pdf import contexte_facture
        soc = SimpleNamespace(nom="X", adresse="", numero_tva="", schema_name="x")
        def f(code, numero, tva=Decimal("21")):
            return SimpleNamespace(stripe_facture=code, numero=numero, montant_ht=Decimal("100"), montant_tva=tva,
                                   statut="paid", licence=SimpleNamespace(societe=soc))
        with mock.patch("licence.pdf.vendeur", return_value={}), mock.patch("core.pays.pays_de_societe", return_value="BE"):
            self.assertEqual(str(contexte_facture(f("in_1", "A1"))["titre"]), "Facture (copie)")
            self.assertEqual(str(contexte_facture(f("manuel-1", "F-7"))["titre"]), "Facture")
            self.assertEqual(str(contexte_facture(f("manuel-2", ""))["titre"]), "Reçu de paiement")
            self.assertEqual(contexte_facture(f("in_1", "A1"))["taux_tva"], Decimal("21.00"))

    def test_urls_et_gabarits(self):
        from django.template.loader import get_template
        from django.urls import reverse
        self.assertTrue(reverse("licence:recapitulatif_pdf").endswith("/recapitulatif/pdf/"))
        self.assertTrue(reverse("licence:facture_pdf", args=[3]).endswith("/facture/3/pdf/"))
        reverse("licence:admin_recapitulatif_pdf", args=[1]); reverse("licence:admin_facture_pdf", args=[1])
        for t in ("licence/pdf/recapitulatif.html", "licence/pdf/facture.html", "licence/admin/societe.html"):
            get_template(t)
