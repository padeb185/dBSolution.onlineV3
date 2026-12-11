from django.test import SimpleTestCase

from .compatibilite import _liens_precis, compatibilites_json


class _Rel(list):
    def all(self):
        return self


class _Moteur:
    def __init__(self, pk, code, boite_id=None):
        self.pk, self.code_moteur, self.boite_id = pk, code, boite_id
        self.motoriste, self.cylindree_l, self.carburant, self.puissance_ch = "VW", 2.0, "ESS", 200

    def get_carburant_display(self):
        return "Essence"


class _Boite:
    def __init__(self, pk, embrayages=()):
        self.pk, self.embrayages = pk, _Rel(embrayages)


class _Embrayage:
    def __init__(self, pk, boites=()):
        self.pk, self.boites, self.fabricant, self.type_embrayage, self.nom_du_type = pk, _Rel(boites), "", "", f"E{pk}"

    def get_fabricant_display(self):
        return ""

    def get_type_embrayage_display(self):
        return ""


class _Variante:
    def __init__(self, pk, moteurs, boites, embrayages, variante=""):
        self.pk, self.voiture_marque_id, self.nom_modele, self.generation, self.phase = pk, 1, "Golf", "VII", "1"
        self.nom_variante = variante
        self.moteurs, self.boites, self.embrayages = _Rel(moteurs), _Rel(boites), _Rel(embrayages)


class CompatibiliteTests(SimpleTestCase):
    def setUp(self):
        self.m_tsi, self.m_tdi = _Moteur("m1", "TSI"), _Moteur("m2", "TDI")
        self.e_tsi, self.e_tdi = _Embrayage("e1"), _Embrayage("e2")
        self.b_man = _Boite("b1", [self.e_tsi, self.e_tdi])
        self.b_dsg = _Boite("b2")
        self.e_tsi.boites = _Rel([self.b_man]); self.e_tdi.boites = _Rel([self.b_man])
        # variante de base avec les deux moteurs ; variantes précises : TSI (manuelle + DSG), TDI (manuelle)
        self.base = _Variante("v0", [self.m_tsi, self.m_tdi], [self.b_man, self.b_dsg], [self.e_tsi, self.e_tdi])
        self.v_tsi = _Variante("v1", [self.m_tsi], [self.b_man, self.b_dsg], [self.e_tsi], "TSI")
        self.v_tdi = _Variante("v2", [self.m_tdi], [self.b_man], [self.e_tdi], "TDI")

    def test_liens_precis(self):
        liens = _liens_precis([self.base, self.v_tsi, self.v_tdi])
        self.assertEqual(liens["m1"], ({"b1", "b2"}, {"e1"}))
        self.assertEqual(liens["m2"], ({"b1"}, {"e2"}))

    def test_json_variante_de_base(self):
        modeles = [self.base, self.v_tsi, self.v_tdi]
        boites = {m.pk: list(m.boites) for m in modeles}
        j = compatibilites_json(modeles, boites)["v0"]
        self.assertEqual([m["id"] for m in j["moteurs"]], ["m1", "m2"])
        self.assertEqual(j["liens_boites"]["m2"], ["b1"])            # TDI : seulement la manuelle
        self.assertEqual(sorted(j["liens_boites"]["m1"]), ["b1", "b2"])
        emb = {e["id"]: e for e in j["embrayages"]}
        self.assertEqual(emb["e1"]["moteurs"], ["m1"])                # embrayage du TSI
        self.assertEqual(emb["e2"]["boites"], ["b1"])
