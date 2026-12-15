"""Tests de la sécurité de connexion de l'application (fonctions sans base de données)."""
from types import SimpleNamespace
from unittest import mock

from django.core.cache import caches
from django.test import SimpleTestCase, override_settings
from rest_framework import exceptions

from . import securite

CACHES_TEST = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "d"},
               "securite": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "s"}}


@override_settings(CACHES=CACHES_TEST)
class SecuriteTests(SimpleTestCase):
    def setUp(self):
        caches["securite"].clear()

    def test_lire_appareil(self):
        self.assertIsNone(securite.lire_appareil({}))
        self.assertIsNone(securite.lire_appareil({"appareil": {"id": "court"}}))
        a = securite.lire_appareil({"appareil": {"id": "x" * 32, "nom": "iPhone", "plateforme": "ios"}})
        self.assertEqual(a, {"id": "x" * 32, "nom": "iPhone", "plateforme": "ios"})

    def test_empreinte_mdp_change_avec_le_mot_de_passe(self):
        u = SimpleNamespace(pk=1, password="pbkdf2$a")
        e = securite.empreinte_mdp(u)
        u.password = "pbkdf2$b"
        self.assertNotEqual(e, securite.empreinte_mdp(u))

    def test_blocage_progressif(self):
        email = "Test@Exemple.be"
        with mock.patch.object(securite, "alerter") as alerte:
            for _i in range(securite.SEUIL_ECHECS - 1):
                securite.noter_echec(email, "u")
            self.assertEqual(securite.attente(email), 0)
            securite.noter_echec(email, "u")
            self.assertTrue(55 <= securite.attente("test@exemple.be") <= 60)   # même compte, casse ignorée
            alerte.assert_called_once()
            securite.noter_echec(email, "u")
            self.assertTrue(115 <= securite.attente(email) <= 120)            # doublement
        securite.effacer_echecs(email)
        self.assertEqual(securite.attente(email), 0)

    def test_code_nouvel_appareil(self):
        envois = []
        with mock.patch.object(securite, "_envoyer_code", lambda u, a, c: envois.append(c)), \
                mock.patch.object(securite, "_langue", lambda u: "fr"):
            user = SimpleNamespace(pk="abc")
            appareil = {"id": "y" * 32, "nom": "Pixel", "plateforme": "android"}
            defi = securite.lancer_verification(user, appareil, None)
        code = envois[0]
        self.assertRegex(code, r"^\d{6}$")
        faux = "000000" if code != "000000" else "111111"
        with self.assertRaises(exceptions.ValidationError):
            securite.verifier_code(defi, faux)
        self.assertEqual(securite.verifier_code(defi, code), ("abc", appareil))
        with self.assertRaises(exceptions.ValidationError):            # usage unique
            securite.verifier_code(defi, code)

    def test_code_trop_d_essais(self):
        envois = []
        with mock.patch.object(securite, "_envoyer_code", lambda u, a, c: envois.append(c)), \
                mock.patch.object(securite, "_langue", lambda u: None):
            defi = securite.lancer_verification(SimpleNamespace(pk=1), {"id": "z" * 32, "nom": "", "plateforme": ""}, None)
        faux = "000000" if envois[0] != "000000" else "111111"
        for _i in range(securite.ESSAIS_CODE):
            with self.assertRaises(exceptions.ValidationError):
                securite.verifier_code(defi, faux)
        with self.assertRaises(exceptions.ValidationError):            # le bon code ne passe plus
            securite.verifier_code(defi, envois[0])

    def test_masquer_email(self):
        self.assertEqual(securite.masquer_email("pierre@exemple.be"), "pi•••@exemple.be")
