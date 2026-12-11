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
        self.assertEqual(regime_tva("FR", "")[0], Decimal("21"))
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
