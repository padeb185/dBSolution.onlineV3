"""Garages officiels repris dans les fournisseurs (synchronisation sans base de données)."""
import contextlib
import uuid
from types import SimpleNamespace as NS
from unittest import mock

from django.test import SimpleTestCase

from .fournisseurs import synchroniser


class FauxQS(list):
    def filter(self, **k):
        def ok(o):
            for cle, v in k.items():
                champ, _s, op = cle.partition("__")
                val = getattr(o, champ, getattr(o, champ + "_id", None))
                if op == "iexact":
                    if (val or "").lower() != v.lower():
                        return False
                elif op == "isnull":
                    if (val is None) != v:
                        return False
                elif val != v:
                    return False
            return True
        return FauxQS(o for o in self if ok(o))

    def exclude(self, pk=None):
        return FauxQS(o for o in self if o.pk != pk)

    def first(self):
        return self[0] if self else None

    def exists(self):
        return bool(self)


class FauxFournisseur:
    base = FauxQS()

    class objects:
        @staticmethod
        def filter(**k):
            return FauxFournisseur.base.filter(**k)

    def __init__(self, **k):
        self.pk = None
        self.nom = self.numero_tva = self.email = self.telephone_fixe = self.adresse_id = None
        self.peppol_id = ""
        self.garage_officiel_id = self.societe_id = None
        self.country_code = "BE"
        self.__dict__.update(k)

    def save(self):
        if self.pk is None:
            self.pk = uuid.uuid4()
            FauxFournisseur.base.append(self)


def garage(**k):
    g = NS(pk=uuid.uuid4(), nom="D'Ieteren Bruxelles", numero_tva="BE 0403.448.140", peppol_id="", email="",
           telephone="", adresse_id=None, adresse=None, societe_id=1)
    g.__dict__.update(k)
    return g


class SynchronisationTests(SimpleTestCase):
    def setUp(self):
        FauxFournisseur.base = FauxQS()
        p = mock.patch("garage_officiel.fournisseurs.transaction.atomic", contextlib.nullcontext)
        p.start()
        self.addCleanup(p.stop)

    def test_creation_et_mise_a_jour(self):
        g = garage()
        f = synchroniser(g, FauxFournisseur)
        self.assertEqual((f.nom, f.numero_tva, f.garage_officiel_id), ("D'Ieteren Bruxelles", "BE0403448140", g.pk))
        g.email = "atelier@example.be"
        self.assertIs(synchroniser(g, FauxFournisseur), f)
        self.assertEqual((len(FauxFournisseur.base), f.email), (1, "atelier@example.be"))

    def test_reprend_fournisseur_existant_meme_tva(self):
        existant = FauxFournisseur(pk=uuid.uuid4(), nom="DIETEREN SA", numero_tva="BE0403448140")
        FauxFournisseur.base.append(existant)
        f = synchroniser(garage(), FauxFournisseur)
        self.assertIs(f, existant)
        self.assertEqual(len(FauxFournisseur.base), 1)

    def test_sans_tva_et_nom_deja_pris(self):
        FauxFournisseur.base.append(FauxFournisseur(pk=uuid.uuid4(), nom="Garage X", numero_tva="BE1",
                                                    garage_officiel_id=uuid.uuid4()))
        g = garage(nom="Garage X", numero_tva="")
        f = synchroniser(g, FauxFournisseur)
        self.assertIsNone(f.numero_tva)
        self.assertTrue(f.nom.startswith("Garage X ("))
