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
