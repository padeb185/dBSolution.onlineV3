from django.test import TestCase

# Create your tests here.



from django.test import SimpleTestCase as _SimpleTestCase


class PneusFerrariTests(_SimpleTestCase):
    """Pneus homologués Ferrari (marquages Pirelli F / F0x, Michelin K1 / K2 / K3)."""

    def test_lignes_valides_et_marquage_ferrari(self):
        from .data.ferrari import LIGNES, pneus_ferrari
        pneus = pneus_ferrari()
        lignes = [l for l in LIGNES.strip().splitlines() if l.strip()]
        self.assertEqual(len(pneus), len(lignes))          # aucune ligne ignorée ni en double
        for p in pneus:
            self.assertIn("(Ferrari)", p["homologation"])
            self.assertTrue(p["vehicules"].startswith("Ferrari "))
            self.assertIn(p["manufacturier"], ("PIRELLI", "MICHELIN"))

    def test_exemples(self):
        from .data.ferrari import pneus_ferrari
        cles = {(p["manufacturier"], p["nom_type"], p["pneus_largeur"], p["pneus_hauteur"], p["pneus_jante"],
                 p["indice_charge"], p["indice_vitesse"], p["numero_oem"]) for p in pneus_ferrari()}
        self.assertIn(("MICHELIN", "Pilot Sport 4 S", "245", "35", "20", "95", "ZR Y", "K1"), cles)   # 296 GTB
        self.assertIn(("PIRELLI", "P Zero (PZ4)", "305", "30", "20", "103", "ZR Y", "F02"), cles)
        self.assertIn(("MICHELIN", "Pilot Alpin 5 SUV", "255", "35", "22", "99", "W", "K1"), cles)   # Purosangue

    def test_dans_le_referentiel(self):
        from .data import tous_les_pneus
        self.assertTrue(any("Ferrari" in (p.get("vehicules") or "") for p in tous_les_pneus()))


class PneusVagTests(_SimpleTestCase):
    """Pneus Pirelli homologués groupe Volkswagen (Audi AO / R0 / RO1…, VW-SEAT-Cupra-Skoda « + »)."""

    def test_lignes_valides(self):
        from .data.vag import LIGNES, pneus_vag
        pneus = pneus_vag()
        lignes = [l for l in LIGNES.strip().splitlines() if l.strip()]
        self.assertEqual(len(pneus), len(lignes))          # aucune ligne ignorée ni en double
        for p in pneus:
            self.assertTrue(p["homologation"])
            self.assertTrue(p["vehicules"])

    def test_exemples(self):
        from .data.vag import pneus_vag
        par_cle = {(p["nom_type"], p["pneus_largeur"], p["pneus_hauteur"], p["pneus_jante"], p["indice_charge"],
                    p["indice_vitesse"], p["numero_oem"]): p for p in pneus_vag()}
        vw = par_cle[("Cinturato P7 (P7C2)", "235", "45", "18", "94", "W", "+")]
        self.assertEqual(vw["vehicules"], "Volkswagen, SEAT, Cupra, Skoda")
        mixte = par_cle[("Scorpion", "235", "55", "19", "101", "T", "AO, +")]
        self.assertEqual(mixte["vehicules"], "Audi ; Volkswagen, SEAT, Cupra, Skoda")
        self.assertIn(("P Zero (PZ4)", "295", "35", "19", "104", "ZR Y", "AO"), par_cle)
        self.assertEqual(par_cle[("Scorpion Winter", "255", "50", "20", "109", "H", "AO")]["type_pneus"], "hiver")

    def test_dans_le_referentiel(self):
        from .data import tous_les_pneus
        self.assertTrue(any("Skoda" in (p.get("vehicules") or "") for p in tous_les_pneus()))


class PneusLamborghiniBentleyTests(_SimpleTestCase):
    """Pneus Pirelli homologués Lamborghini (L, L1) et Bentley (B, B1, BH, BH1, BL)."""

    def test_lignes_valides(self):
        from .data.lamborghini_bentley import LIGNES, pneus_lamborghini_bentley
        pneus = pneus_lamborghini_bentley()
        self.assertEqual(len(pneus), len([l for l in LIGNES.strip().splitlines() if l.strip()]))
        for p in pneus:
            self.assertTrue(p["vehicules"].startswith(("Lamborghini", "Bentley")), p["vehicules"])
            self.assertNotIn("non précisé", p["vehicules"])

    def test_exemples(self):
        from .data.lamborghini_bentley import pneus_lamborghini_bentley
        par_cle = {(p["nom_type"], p["pneus_largeur"], p["pneus_hauteur"], p["pneus_jante"], p["indice_charge"],
                    p["indice_vitesse"], p["numero_oem"]): p for p in pneus_lamborghini_bentley()}
        urus = par_cle[("P Zero (PZ5)", "285", "40", "22", "110", "ZR Y", "L1")]
        self.assertEqual(urus["vehicules"], "Lamborghini Urus 22\" (AV)")
        bentayga = par_cle[("P Zero", "285", "40", "22", "110", "ZR Y", "B1")]
        self.assertEqual(bentayga["vehicules"], "Bentley Bentayga 22\"")
        self.assertEqual(par_cle[("Winter Sottozero 3", "305", "35", "21", "109", "W", "B")]["type_pneus"], "hiver")


class PneusMiniTests(_SimpleTestCase):
    """Pneus de la liste officielle MINI (monte d'origine, Standard / RSC)."""

    def test_lignes_valides_et_cles_uniques(self):
        from .data.mini import MODELES, analyser_mini, pneus_mini
        for bloc in MODELES.values():
            for ligne in bloc.strip().splitlines():
                if ligne.strip():
                    self.assertIsNotNone(analyser_mini(ligne.split("|")[1]), ligne)
        pneus = pneus_mini()
        cles = [(p["manufacturier"], p["nom_type"], p["pneus_largeur"], p["pneus_hauteur"], p["pneus_jante"],
                 p["indice_charge"], p["indice_vitesse"], p["numero_oem"]) for p in pneus]
        self.assertEqual(len(cles), len(set(cles)))       # aucun pneu perdu par le dédoublonnage du référentiel

    def test_exemples(self):
        from .data.mini import pneus_mini
        par_cle = {(p["manufacturier"], p["nom_type"], p["pneus_largeur"], p["pneus_hauteur"], p["pneus_jante"],
                    p["indice_charge"], p["indice_vitesse"]): p for p in pneus_mini()}
        rsc = par_cle[("HANKOOK", "Monte d'origine MINI Run Flat", "205", "45", "17", "88", "W")]
        self.assertIn("MINI John Cooper Works (F66)", rsc["vehicules"])
        self.assertEqual(par_cle[("CONTINENTAL", "Monte d'origine MINI M+S", "205", "65", "17", "100", "H")]
                         ["type_pneus"], "4saisons")

    def test_dans_le_referentiel(self):
        from .data import tous_les_pneus
        self.assertTrue(any("MINI Countryman" in (p.get("vehicules") or "") for p in tous_les_pneus()))


class UnitesPneusTests(_SimpleTestCase):
    """Indices de charge (kg / lb), de vitesse (km/h / mph) et choix des unités d'affichage."""

    def test_vitesse_kmh_mph(self):
        from .imperial import libelle_vitesse, vitesse_kmh, vitesse_mph
        self.assertEqual((vitesse_kmh("V"), vitesse_mph("V")), (240, 149))
        self.assertEqual((vitesse_kmh("H"), vitesse_mph("H")), (210, 130))
        self.assertEqual(vitesse_mph("ZR Y"), 186)
        self.assertEqual(libelle_vitesse("ZR Y", mph=True), "ZR Y (>186 mph / >300 km/h)")
        self.assertEqual(libelle_vitesse("W"), "W (270 km/h)")
        self.assertIsNone(vitesse_mph(""))

    def test_indices(self):
        from .imperial import libelle_indices
        self.assertEqual(libelle_indices("91", "V"), "91V")
        self.assertEqual(libelle_indices("91", "V", imperial=True, mph=True), "91V · 1356 lb · 149 mph")
        self.assertEqual(libelle_indices("95", "ZR Y", mph=True), "95Y · >186 mph")

    def test_choix_des_unites(self):
        from .imperial import preferences_affichage as p
        self.assertEqual(p("US"), {"imperial": True, "mph": True})            # utilisateur aux États-Unis
        self.assertEqual(p("GB"), {"imperial": False, "mph": True})           # miles, charge en kg
        self.assertEqual(p("BE"), {"imperial": False, "mph": False})
        self.assertEqual(p("BE", distance="mi"), {"imperial": True, "mph": True})   # compteur en miles
        self.assertEqual(p("BE", systeme="imperial"), {"imperial": True, "mph": True})
        self.assertEqual(p("US", systeme="metrique", distance="km"), {"imperial": False, "mph": False})


class PneuCascadeMaintenanceTests(_SimpleTestCase):
    """Maintenances pneus : manufacturier → nom → taille → pneu, option vide = même référence."""

    def test_ordre_des_champs_et_widget(self):
        from maintenance.pneus.forms import ControlePneusForm
        from .widgets import SelectPneuCascade
        form = ControlePneusForm(user=None, exemplaire=None)
        noms = [n for n in form.fields if n.startswith("pneu_train_av")]
        i = noms.index("pneu_train_av_fabricant")
        self.assertLess(i, noms.index("pneu_train_av_filtre_nom"))
        self.assertEqual(noms[noms.index("pneu_train_av_filtre_nom"):noms.index("pneu_train_av_nouveau") + 1],
                         ["pneu_train_av_filtre_nom", "pneu_train_av_filtre_taille", "pneu_train_av_nouveau"])
        self.assertIsInstance(form.fields["pneu_train_ar_nouveau"].widget, SelectPneuCascade)
        self.assertIn("même référence", str(form.fields["pneu_train_av_nouveau"].empty_label))

    def test_libelle_et_options(self):
        from types import SimpleNamespace
        from .widgets import SelectPneuCascade, libelle_pneu, taille_pneu
        p = SimpleNamespace(pk=1, manufacturier="MICHELIN", nom_type="Pilot Sport 5", pneus_largeur="225",
                            pneus_hauteur="45", pneus_jante="17", indice_charge="94", indice_vitesse="ZR Y",
                            numero_oem="AO", get_type_pneus_display=lambda: "Été")
        self.assertEqual(taille_pneu(p), "225/45 ZR17")
        self.assertEqual(libelle_pneu(p), "Pilot Sport 5 – 225/45 ZR17 94Y (AO)")
        w = SelectPneuCascade(prefixe="pneu_train_av", textes={"tous": "— Tous —"})
        opt = w.create_option("x", SimpleNamespace(instance=p, __str__=lambda s: "1"), "lib", False, 0)
        self.assertEqual((opt["attrs"]["data-fabricant"], opt["attrs"]["data-taille"]), ("MICHELIN", "225/45 ZR17"))
        html = w.render("pneu_train_av_nouveau", None, {"id": "id_pneu_train_av_nouveau"})
        self.assertIn('id_" + p + "_filtre_nom', html)


class PneusBMWTests(_SimpleTestCase):
    """Liste officielle BMW (bmw.co.uk, pneus étoilés) : analyse et intégration au référentiel."""

    def test_analyse(self):
        from .data.bmw import analyser_bmw
        d = analyser_bmw("HL 255/35 R 21 101 Y XL RSC")
        self.assertEqual((d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
                          d["indice_vitesse"]), ("255", "35", "21", "101", "Y"))
        self.assertEqual(d["marquages"], "* HL XL")
        self.assertTrue(d["_runflat"])
        self.assertIn("ZR", analyser_bmw("245/35 ZR 19 93 Y XL HP")["marquages"].split())

    def test_pneus(self):
        from .data import tous_les_pneus
        from .data.bmw import pneus_bmw
        pneus = pneus_bmw()
        self.assertGreater(len(pneus), 300)
        for p in pneus:
            self.assertTrue(p["vehicules"].startswith("BMW "), p["vehicules"])
            self.assertEqual(p["homologation"], "* (BMW)")
        self.assertTrue(any("(arrière)" in p["vehicules"] for p in pneus))
        self.assertTrue(any(p["nom_type"].endswith("Run Flat") for p in pneus))
        # BMW M et BMW i
        self.assertTrue(any("BMW M3 Berline" in p["vehicules"] for p in pneus))
        self.assertTrue(any("BMW iX5" in p["vehicules"] for p in pneus))
        self.assertTrue(any(p["nom_type"] == "Monte d'origine BMW (UHP)" for p in pneus))
        self.assertTrue(any(p["nom_type"] == "Monte d'origine BMW" and p["manufacturier"] == "GOODYEAR"
                            and (p["pneus_largeur"], p["pneus_jante"]) == ("205", "17") for p in tous_les_pneus()))


class PneusAbarthTests(_SimpleTestCase):
    """Monte d'origine Abarth sourcée (fiche Stellantis 600e, OE 500e, 595 Momento) : format et intégration."""

    def test_pneus(self):
        from .data import tous_les_pneus
        from .data.abarth import analyser_abarth, pneus_abarth
        from .models import VoiturePneus
        d = analyser_abarth("205/40 ZR 17 84 W XL")
        self.assertEqual((d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
                          d["indice_vitesse"], d["marquages"]), ("205", "40", "17", "84", "W", "XL ZR"))
        pneus = pneus_abarth()
        self.assertEqual(len(pneus), 3)
        fabricants = dict(VoiturePneus._meta.get_field("manufacturier").choices)
        charges = dict(VoiturePneus._meta.get_field("indice_charge").choices)
        vitesses = dict(VoiturePneus._meta.get_field("indice_vitesse").choices)
        for p in pneus:
            self.assertIn(p["manufacturier"], fabricants)
            self.assertIn(p["indice_charge"], charges)
            self.assertIn(p["indice_vitesse"], vitesses)
            self.assertTrue(p["vehicules"].startswith("Abarth "))
        pse = next(p for p in pneus if p["nom_type"] == "Pilot Sport EV")
        self.assertIn("Abarth 600e Turismo", pse["vehicules"])
        self.assertTrue(any(p["nom_type"] == "Potenza Sport" and p["manufacturier"] == "BRIDGESTONE"
                            and p.get("vehicules", "").startswith("Abarth 500e") for p in tous_les_pneus()))

    def test_homologation(self):
        from .conseil import homologue_pour
        self.assertTrue(homologue_pour("Monte d'origine (Abarth)", "Abarth"))
        self.assertFalse(homologue_pour("Monte d'origine (Abarth)", "Fiat"))


class PneusPeugeotTests(_SimpleTestCase):
    """Monte d'origine Peugeot sourcée (communiqué Michelin 3008 / E-3008, 508 PSE) et code PE."""

    def test_pneus(self):
        from .data.peugeot import pneus_peugeot
        from .models import VoiturePneus
        pneus = pneus_peugeot()
        self.assertEqual(len(pneus), 8)
        fabricants = dict(VoiturePneus._meta.get_field("manufacturier").choices)
        self.assertTrue(all(p["manufacturier"] in fabricants for p in pneus))
        charges = dict(VoiturePneus._meta.get_field("indice_charge").choices)
        vitesses = dict(VoiturePneus._meta.get_field("indice_vitesse").choices)
        for p in pneus:
            self.assertIn(p["indice_charge"], charges)
            self.assertIn(p["indice_vitesse"], vitesses)
            self.assertTrue(p["vehicules"].startswith("Peugeot "))
        self.assertEqual(sum(p["type_pneus"] == "4saisons" for p in pneus), 2)

    def test_homologation(self):
        from .conseil import homologue_pour
        self.assertTrue(homologue_pour("Monte d'origine (Peugeot)", "Peugeot"))
        self.assertTrue(homologue_pour("PE (Peugeot)", "PEUGEOT"))
        self.assertFalse(homologue_pour("Monte d'origine (Peugeot)", "Citroën"))


class PneusRenaultTests(_SimpleTestCase):
    """Monte d'origine Renault / Renault Sport sourcée et marquage R."""

    def test_pneus(self):
        from .data.renault import pneus_renault
        from .models import VoiturePneus
        pneus = pneus_renault()
        self.assertEqual(len(pneus), 10)
        champs = {c: dict(VoiturePneus._meta.get_field(c).choices)
                  for c in ("manufacturier", "indice_charge", "indice_vitesse")}
        for p in pneus:
            for c, choix in champs.items():
                self.assertIn(p[c], choix, (c, p))
            self.assertTrue(p["vehicules"].startswith("Renault "))
        s001 = next(p for p in pneus if p["nom_type"] == "Potenza S001")
        self.assertIn("Mégane R.S. Trophy (2018)", s001["vehicules"])
        r5 = next(p for p in pneus if p["nom_type"] == "EcoContact 6 Q")
        self.assertEqual(r5["homologation"], "R (Renault)")

    def test_homologation(self):
        from .conseil import homologue_pour
        self.assertTrue(homologue_pour("R (Renault)", "Renault"))
        self.assertTrue(homologue_pour("Monte d'origine (Renault)", "RENAULT"))
        self.assertFalse(homologue_pour("R (Renault)", "Dacia"))


class PneusMiniAnciensTests(_SimpleTestCase):
    """Listes officielles MINI des générations précédentes (F54, F55, F56, F57, F60)."""

    def test_pneus(self):
        from .data.mini import pneus_mini
        from .models import VoiturePneus
        pneus = pneus_mini()
        fabricants = dict(VoiturePneus._meta.get_field("manufacturier").choices)
        for p in pneus:
            self.assertIn(p["manufacturier"], fabricants, p)
        modeles = " ; ".join(p["vehicules"] for p in pneus)
        for m in ("F56, 2014-2024", "F55, 2014-2024", "F57, 2016-2024", "F54, 2015-2024", "F60, 2017-2024"):
            self.assertIn(m, modeles)
        # Runflat indiqué seulement dans la colonne STD/RSC (liste F54)
        self.assertTrue(any(p["nom_type"].endswith("Run Flat") and "F54" in p["vehicules"]
                            and (p["pneus_largeur"], p["pneus_jante"]) == ("225", "17") for p in pneus))
        self.assertTrue(any(p["manufacturier"] == "NOKIAN" for p in pneus))


class PneusMercedesTests(_SimpleTestCase):
    """Monte d'origine Mercedes-Benz / AMG / EQ (communiqués Continental, Michelin) et sous-marques."""

    def test_pneus(self):
        from .data.mercedes import pneus_mercedes
        from .models import VoiturePneus
        pneus = pneus_mercedes()
        self.assertEqual(len(pneus), 47)
        champs = {c: dict(VoiturePneus._meta.get_field(c).choices)
                  for c in ("manufacturier", "indice_charge", "indice_vitesse", "type_pneus")}
        for p in pneus:
            for c, choix in champs.items():
                self.assertIn(p[c], choix, (c, p))
        hl = [p for p in pneus if "HL" in p["marquages"].split()]
        self.assertEqual(len(hl), 3)
        self.assertTrue(any(p["homologation"] == "MO1A (AMG, Mercedes-Benz)" for p in pneus))

    def test_sous_marques(self):
        from .conseil import homologue_pour
        for marque in ("Mercedes-Benz", "Mercedes-AMG", "Mercedes-Maybach", "Maybach", "Mercedes-EQ"):
            self.assertTrue(homologue_pour("MO (Mercedes-Benz)", marque), marque)
            self.assertTrue(homologue_pour("Monte d'origine (Mercedes-Benz)", marque), marque)
        self.assertFalse(homologue_pour("MO (Mercedes-Benz)", "BMW"))


class PneusCupraBydTests(_SimpleTestCase):
    """Monte d'origine Cupra (marquage +) et BYD (communiqués Goodyear, Continental)."""

    def test_pneus(self):
        from .conseil import homologue_pour
        from .data.byd import pneus_byd
        from .data.cupra import pneus_cupra
        from .models import VoiturePneus
        champs = {c: dict(VoiturePneus._meta.get_field(c).choices)
                  for c in ("manufacturier", "indice_charge", "indice_vitesse")}
        cupra, byd = pneus_cupra(), pneus_byd()
        self.assertEqual((len(cupra), len(byd)), (4, 3))
        for p in cupra + byd:
            for c, choix in champs.items():
                self.assertIn(p[c], choix, (c, p))
        born = [p for p in cupra if p["vehicules"] == "Cupra Born"]
        self.assertTrue(all(homologue_pour(p["homologation"], "Cupra") for p in born))
        self.assertTrue(all(homologue_pour(p["homologation"], "BYD") for p in byd))
        self.assertFalse(homologue_pour(byd[0]["homologation"], "Tesla"))


class PneusTeslaTests(_SimpleTestCase):
    """Liste officielle Tesla (tesla.com/de_LU/tyrelabelling)."""

    def test_pneus(self):
        from .conseil import homologue_pour
        from .data.tesla import pneus_tesla
        from .models import VoiturePneus
        pneus = pneus_tesla()
        champs = {c: dict(VoiturePneus._meta.get_field(c).choices)
                  for c in ("manufacturier", "indice_charge", "indice_vitesse")}
        for p in pneus:
            for c, choix in champs.items():
                self.assertIn(p[c], choix, (c, p))
            self.assertTrue(homologue_pour(p["homologation"], "Tesla"))
        modeles = " ; ".join(p["vehicules"] for p in pneus)
        for m in ("Model S", "Model X", "Model 3", "Model Y"):
            self.assertIn("Tesla " + m, modeles)
        self.assertGreater(len(pneus), 45)


class PneusToyotaTests(_SimpleTestCase):
    """Monte d'origine Toyota / Toyota GR sourcée (communiqués, catalogue Michelin)."""

    def test_pneus(self):
        from .conseil import homologue_pour
        from .data.toyota import pneus_toyota
        from .models import VoiturePneus
        pneus = pneus_toyota()
        self.assertEqual(len(pneus), 9)
        champs = {c: dict(VoiturePneus._meta.get_field(c).choices)
                  for c in ("manufacturier", "indice_charge", "indice_vitesse")}
        for p in pneus:
            for c, choix in champs.items():
                self.assertIn(p[c], choix, (c, p))
            self.assertTrue(homologue_pour(p["homologation"], "Toyota"))
        self.assertTrue(homologue_pour("TOY (Toyota)", "TOYOTA"))
        self.assertFalse(homologue_pour("TOY (Toyota)", "Lexus"))


class TailleMotorsportTests(_SimpleTestCase):
    """Pneus pluie de course : « 300/680R18 » = largeur / diamètre extérieur (mm) / jante, sans indices."""

    def test_analyse(self):
        from voiture.voiture_pneus.data.michelin import analyser
        d = analyser("300/680R18")
        self.assertEqual((d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
                          d["indice_vitesse"]), ("300", "680", "18", "", ""))
        self.assertEqual(analyser("225/45R17 94Y")["pneus_hauteur"], "45")
        self.assertEqual(analyser("285/645-18")["pneus_hauteur"], "645")  # notation Pirelli
        d = analyser("225/45ZR17")  # pneu de compétition sans indice publié
        self.assertEqual((d["pneus_hauteur"], d["indice_charge"], d["indice_vitesse"]), ("45", "", ""))
        d = analyser("30/65-18")  # notation Michelin en cm
        self.assertEqual((d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"]), ("300", "650", "18"))

    def test_diametre_us(self):
        from voiture.voiture_pneus.imperial import dimension_us
        self.assertEqual(dimension_us("300", "680", "18")["diametre_po"], 26.8)

    def test_referentiel_pluie(self):
        from voiture.voiture_pneus.data.pluie import pneus_pluie
        pneus = pneus_pluie()
        self.assertTrue(pneus)
        self.assertTrue(all(p["type_pneus"] == "pluie" and int(p["pneus_hauteur"]) >= 500 for p in pneus))



class MemeDimensionAutresManufacturiersTests(_SimpleTestCase):
    """Un véhicule cité pour un pneu reçoit aussi les pneus de même dimension des autres manufacturiers."""

    def test_convient_aussi(self):
        from .data import _meme_dimension
        base = dict(type_pneus="ete", pneus_largeur="165", pneus_hauteur="", pneus_jante="15", marquages="",
                    numero_oem="", homologation="")
        pneus = [
            {**base, "manufacturier": "PIRELLI", "nom_type": "Cinturato CA67", "indice_charge": "86",
             "indice_vitesse": "H", "vehicules": "Porsche 356 B"},
            {**base, "manufacturier": "MICHELIN", "nom_type": "XAS", "indice_charge": "86", "indice_vitesse": "V"},
            {**base, "manufacturier": "MICHELIN", "nom_type": "XZX", "indice_charge": "86", "indice_vitesse": "S"},
            {**base, "manufacturier": "PIRELLI", "nom_type": "Cinturato CN36", "pneus_hauteur": "80",
             "indice_charge": "87", "indice_vitesse": "V"},
            {**base, "manufacturier": "AVON", "nom_type": "Diagonal", "marquages": "DIAGONAL", "indice_charge": "",
             "indice_vitesse": ""},
        ]
        res = {(d["manufacturier"], d["nom_type"]): d for d in _meme_dimension(pneus)}
        self.assertEqual(res[("MICHELIN", "XAS")]["vehicules_dimension"], "Porsche 356 B")       # indices suffisants
        self.assertNotIn("vehicules_dimension", res[("MICHELIN", "XZX")])                       # S < H : exclu
        self.assertEqual(res[("PIRELLI", "Cinturato CN36")]["vehicules_dimension"], "Porsche 356 B")  # 165 R 15 = 165/80
        self.assertNotIn("vehicules_dimension", res[("AVON", "Diagonal")])                      # construction différente
        self.assertNotIn("vehicules_dimension", res[("PIRELLI", "Cinturato CA67")])             # monte citée inchangée
        self.assertEqual(res[("PIRELLI", "Cinturato CA67")]["vehicules"], "Porsche 356 B")
