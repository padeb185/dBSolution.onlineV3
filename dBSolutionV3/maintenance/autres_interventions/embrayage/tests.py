from types import SimpleNamespace as NS

from django.test import SimpleTestCase

from .models import Embrayage, TypeEmbrayageBoite as T
from .type_boite import champ_masque, type_embrayage_vehicule


class TypeEmbrayageTests(SimpleTestCase):
    """Embrayages des boîtes automatiques : type déduit du véhicule et pièces proposées."""

    def _ex(self, emb=None, boite=None):
        return NS(voiture_embrayage=emb, voiture_boite=boite)

    def test_type_depuis_embrayage(self):
        sec = NS(nom_du_type="Double embrayage à sec (DQ200), volant bi-masse", type_lubrification="SEC",
                 butee_embrayage="AUTOMATIQUE", plateau_pression="AUTOMATIQUE")
        huile = NS(nom_du_type="Double embrayage à bain d'huile", type_lubrification="BAIN_HUILE",
                   butee_embrayage="AUTOMATIQUE", plateau_pression="AUTOMATIQUE")
        robot = NS(nom_du_type="Mono-disque à sec à commande automatique", type_lubrification="SEC",
                   butee_embrayage="AUTOMATIQUE", plateau_pression="AUTOMATIQUE")
        manuel = NS(nom_du_type="Mono-disque à sec, Ø228 mm", type_lubrification="SEC",
                    butee_embrayage="CONCENTRIQUES", plateau_pression="CLASSIQUE")
        self.assertEqual(type_embrayage_vehicule(self._ex(sec)), T.DOUBLE_SEC)
        self.assertEqual(type_embrayage_vehicule(self._ex(huile)), T.DOUBLE_HUILE)
        self.assertEqual(type_embrayage_vehicule(self._ex(robot)), T.ROBOTISE)
        self.assertEqual(type_embrayage_vehicule(self._ex(manuel)), T.MANUEL)

    def test_type_depuis_boite(self):
        self.assertEqual(type_embrayage_vehicule(self._ex(boite=NS(nom_du_type="DSG 7 (DQ200)", type_de_boite="AUTOMATIQUE"))), T.DOUBLE_SEC)
        self.assertEqual(type_embrayage_vehicule(self._ex(boite=NS(nom_du_type="PDK 8", type_de_boite="AUTOMATIQUE"))), T.DOUBLE_HUILE)
        self.assertEqual(type_embrayage_vehicule(self._ex(boite=NS(nom_du_type="ZF 8HP", type_de_boite="AUTOMATIQUE"))), T.SANS)
        self.assertEqual(type_embrayage_vehicule(self._ex(boite=NS(nom_du_type="Easytronic", type_de_boite="SEMI-AUTOMATIQUE"))), T.ROBOTISE)
        self.assertEqual(type_embrayage_vehicule(self._ex()), T.MANUEL)
        self.assertEqual(type_embrayage_vehicule(None), T.MANUEL)

    def test_champs_masques(self):
        self.assertTrue(champ_masque("disque_embrayage_prix", T.DOUBLE_SEC))
        self.assertFalse(champ_masque("double_embrayage_prix", T.DOUBLE_SEC))
        self.assertTrue(champ_masque("huile_boite_dct", T.DOUBLE_SEC))
        self.assertFalse(champ_masque("huile_boite_dct_quantite", T.DOUBLE_HUILE))
        self.assertTrue(champ_masque("double_embrayage", T.MANUEL))
        self.assertFalse(champ_masque("disque_embrayage", T.MANUEL))
        self.assertFalse(champ_masque("volant_moteur", T.SANS))

    def test_rapport_double_embrayage(self):
        e = Embrayage(type_embrayage_boite=T.DOUBLE_HUILE, double_embrayage="REMPLACE", double_embrayage_quantite=1,
                      double_embrayage_prix=900, huile_boite_dct="REMPLACE", huile_boite_dct_quantite=6,
                      huile_boite_dct_prix=15)
        r = e.generer_rapport_remplacement()
        self.assertEqual(r["total_general"], 990)
        libelles = [c["libelle"] for c in e.composants_boite_auto()]
        self.assertEqual(len(libelles), 5)   # double embrayage, actionneur, huile, filtre, apprentissage
