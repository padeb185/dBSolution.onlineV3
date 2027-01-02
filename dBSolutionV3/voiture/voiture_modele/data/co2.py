"""
Taux de CO2 (g/km) des variantes du référentiel, vendues depuis 1987 (ANNEE_MINI).
Aucune valeur officielle n'existe avant 1996 environ : ces variantes restent vides.

    from voiture.voiture_modele.data.co2 import co2_variante
    co2_variante("Audi", ligne)  ->  (118, "WLTP")  ou  None

Norme : "WLTP" (valeurs mesurées depuis 2018) ou "NEDC" (valeurs d'homologation antérieures).
Les deux cycles ne sont pas comparables : une valeur NEDC est plus basse que la valeur WLTP
de la même voiture ; elle ne convient qu'aux barèmes de taxes de son époque.
"EPA" : voitures américaines vendues depuis 2013 (co2_epa.py), cycle américain, grammes par mile convertis
en g/km ; jamais utilisée par le simulateur d'achat (taxes).
co2_rdw.py : valeurs d'homologation relevées dans le registre public néerlandais (RDW), WLTP ou NEDC.

Deux origines :
  1. règle automatique : une variante 100 % électrique (batterie, pas de réservoir) émet 0 g/km
     à l'échappement, quelle que soit la norme ;
  2. valeurs sourcées, saisies par marque dans CO2 ci-dessous :
        "Marque": [(modele, generation, phase, variante, co2, norme, source), ...]
     generation / phase : "" pour « toutes ». source : clé de SOURCES.
     Quand une variante couvre plusieurs carrosseries, boîtes ou tailles de roues, la valeur retenue
     est la plus basse publiée pour cette motorisation (version de base) ; une voiture précise peut
     donc être un peu au-dessus : la valeur du certificat de conformité prime toujours.

Chargement : python manage.py populate_voitures --all   (champs co2_g_km et co2_norme).
"""

SOURCES = {
    # clé : (libellé, adresse)
    "dacia_hu": ("Dacia Hongrie, affiche consommation / CO2 / bruit des véhicules neufs (WLTP)",
                 "https://dacia.hu/CountriesData/Hungary/images/emisszio/Emisszio_plakat_Dacia.pdf"),
    "dacia_gr": ("Dacia Grèce, tarif officiel déposé à l'AADE (colonne CO2 g/km), 14/07/2025 et 06/02/2026",
                 "https://www.dacia.gr/CountriesData/Greece/images/DaciaPricelists/Timokatalogos-Epivatika-Dacia-20260206.pdf"),
    "dacia_ie": ("Dacia Irlande, retail pricelist (CO2 emissions WLTP)",
                 "https://cdn.group.renault.com/dac/ie/pricelist/pricelist-Jan-2027.pdf.asset.pdf/4cc36c7e8c.pdf"),
    "dacia_ch": ("Dacia Suisse, liste de prix Jogger (CO2 WLTP)",
                 "https://cdn.group.renault.com/dac/ch/dacia-new-cars/pricelists/Dacia_Jogger_PL_d.pdf.asset.pdf/a6d0643919.pdf"),
    "toyota_ch_ycross": ("Toyota Suisse, liste de prix Yaris Cross, valable dès le 01.05.2026 (CO2 WLTP)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Yaris_Cross_de_05.pdf"),
    "toyota_de_ycross": ("Toyota Allemagne, Yaris Cross Preise und Fakten 04/2023 (CO2 WLTP 116–101 g/km)",
                         "https://www.toyota.de/content/dam/toyota/nmsc/germany/downloads/yaris-cross/Toyota_YarisCross_PL_04_23_c.pdf"),
    "toyota_ch_ccross": ("Toyota Suisse, liste de prix Corolla Cross, valable dès le 01.05.2025 (CO2 WLTP)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/preislisten/PL_Corolla_Cross_de.pdf"),
    "toyota_de_rav4": ("Toyota Allemagne, RAV4 Preise und Fakten 11/2024 (AWD-i 222 ch : 128–132 g/km WLTP)",
                       "https://www.toyota.de/content/dam/toyota/nmsc/germany/downloads/rav4/Toyota_RAV4_PL_11_24_a.pdf"),
    "toyota_ch_rav4": ("Toyota Suisse, liste de prix RAV4, valable dès le 27.07.2026 (CO2 WLTP)",
                       "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_RAV4_HEV_PHEV_de_07.pdf"),
    "toyota_de_chr": ("Toyota Allemagne, C-HR Preise und Fakten 01/2025 (2.0 Hybrid AWD-i : 115–116 g/km WLTP)",
                      "https://toyota.de/content/dam/toyota/nmsc/germany/downloads/toyota-c-hr/Toyota_C-HR_PL_01_25_j.pdf"),
    "audi_at_a3": ("Audi Autriche, A3 Sportback TFSI e (CO2 pondéré combiné WLTP : 40 TFSI e 6–8 g/km, 45 TFSI e 7–9 g/km)",
                   "https://www.audi.at/a3/a3-sportback-tfsi-e"),
    "audi_td_a3_45": ("Audi MediaCenter, fiche technique A3 Sportback 45 TFSI e S tronic 180 kW, 14/03/2024 (CO2 pondéré WLTP 31–26 g/km)",
                      "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1183/file_de/9c8d39ef4ae84402a0683333ddabb044fa2f2d6b/TD-Audi-A3-Sportback-45-TFSIe-S_tronic-180kW_240314.pdf"),
    "bmw_de_5er": ("BMW Allemagne, liste de prix Série 5 berline (CO2 pondéré WLTP : 530e 39–30, 545e xDrive 51–37 g/km)",
                   "https://www.press.bmwgroup.com/deutschland/article/attachment/T0405048DE/634492"),
    "bmw_de_x5": ("BMW Allemagne, liste de prix X5 (xDrive45e : CO2 NEDC 47–37, WLTP 39–27 g/km)",
                  "https://www.press.bmwgroup.com/deutschland/article/attachment/T0322782DE/560375"),
    "bmw_nl_x1": ("BMW Group PressClub Pays-Bas, X1 xDrive25e 09/2019 (CO2 à partir de 40 g/km WLTP, 43 NEDC)",
                  "https://www.press.bmwgroup.com/netherlands/photo/compilation/T0304841NL/prijzen-nieuwe-bmw-x1-xdrive25e-bekend"),
    "bmw_cy_phev": ("BMW Chypre, hybrides rechargeables (X5 xDrive50e : CO2 WLTP 28–19 g/km)",
                    "https://www.bmw.com.cy/en/electric-cars/plug-in-hybrid.html"),
    "bmw_poster_2024": ("BMW Allemagne, tableau des émissions 2024 (X3 xDrive30e G01 : 65 g/km pondéré WLTP)",
                        "https://www.gdp.de/Nordrhein-Westfalen/Angebote%20f%C3%BCr%20Mitglieder/BMW_2024_emissionsposter.pdf"),
    "vca_main": ("VCA, New Car Fuel Consumption and Emission Figures 2021–2026 : ligne retenue à la main "
                 "(modèle, millésime et désignation lus un à un ; valeur basse de la paire publiée)",
                 "https://carfueldata.vehicle-certification-agency.gov.uk/downloads/default.aspx"),
}

CO2 = {
    "Mercedes-Benz": [
        ("Classe C", "W205", "2", "C 300 e 320", 34, "WLTP", "vca_main"),      # C-Class Saloon MY 2021.5, 1991 cm3
        ("Classe C", "W206", "2", "C 300 e 313", 12, "WLTP", "vca_main"),      # C-Class Saloon MY 2026
        ("Classe S", "W223", "1", "S 450 e 367", 14, "WLTP", "vca_main"),      # S-Class Saloon MY 2025
        ("Classe S", "W223", "2", "S 450 e 435", 52, "WLTP", "vca_main"),      # S-Class Saloon MY 2026, S 450 e L
        ("CLE", "C236", "1", "CLE 200 204", 145, "WLTP", "vca_main"),          # CLE Coupé MY 2024
    ],
    "Hyundai": [
        ("Tucson", "NX4", "2", "Plug-in 4x4 252", 28, "WLTP", "vca_main"),     # TUCSON PHEV 1.6T 4WD MY25
        ("Santa Fe", "TM", "2", "Plug-in 4x4 265", 37, "WLTP", "vca_main"),    # SANTA FE PHEV 1.6T 4WD MY23
    ],
    "Kia": [
        ("Sportage", "NQ5", "1", "1.6 T-GDi HEV 230", 129, "WLTP", "vca_main"),  # Sportage MY22 HEV 2WD
    ],
    "BMW": [
        ("Série 5", "G30", "2", "530e 292", 30, "WLTP", "bmw_de_5er"),
        ("Série 5", "G30", "2", "545e 394", 37, "WLTP", "bmw_de_5er"),
        ("X5", "G05", "1", "xDrive45e 394", 27, "WLTP", "bmw_de_x5"),
        ("X5", "G05", "2", "xDrive50e 489", 19, "WLTP", "bmw_cy_phev"),
        ("X1", "F48", "2", "xDrive25e 220", 40, "WLTP", "bmw_nl_x1"),
        ("X3", "G01", "2", "xDrive30e 292", 65, "WLTP", "bmw_poster_2024"),
    ],
    # Hybrides rechargeables : valeur pondérée combinée (celle du certificat de conformité).
    "Audi": [
        ("A3", "8Y", "1", "45 TFSI e 245", 26, "WLTP", "audi_td_a3_45"),
        ("A3", "8Y", "2", "TFSI e 204", 6, "WLTP", "audi_at_a3"),
        ("A3", "8Y", "2", "TFSI e 272", 7, "WLTP", "audi_at_a3"),
    ],
    "Toyota": [
        ("Yaris Cross", "XP210", "1", "1.5 Hybrid 116", 101, "WLTP", "toyota_de_ycross"),
        ("Yaris Cross", "XP210", "2", "1.5 Hybrid 116", 102, "WLTP", "toyota_ch_ycross"),
        ("Corolla Cross", "XG10", "1", "2.0 Hybrid 197", 114, "WLTP", "toyota_ch_ccross"),
        ("Corolla Cross", "XG10", "1", "2.0 Hybrid AWD-i 197", 120, "WLTP", "toyota_ch_ccross"),
        ("C-HR", "AX20", "1", "2.0 Hybrid AWD-i 197", 115, "WLTP", "toyota_de_chr"),
        ("RAV4", "XA50", "1", "2.5 Hybrid AWD-i 222", 128, "WLTP", "toyota_de_rav4"),
        ("RAV4", "XA60", "1", "2.5 Hybrid 185", 112, "WLTP", "toyota_ch_rav4"),
        ("RAV4", "XA60", "1", "2.5 Hybrid AWD-i 194", 121, "WLTP", "toyota_ch_rav4"),
    ],
    # Bicarburation essence / GPL (ECO-G) : valeur en mode GPL, celle des tarifs officiels.
    "Dacia": [
        ("Sandero", "BJI", "1", "SCe 65", 120, "WLTP", "dacia_hu"),
        ("Sandero", "BJI", "1", "TCe 90", 118, "WLTP", "dacia_hu"),
        ("Sandero", "BJI", "1", "TCe 100 ECO-G 100", 105, "WLTP", "dacia_gr"),
        ("Sandero", "BJI", "1", "Stepway TCe 90", 119, "WLTP", "dacia_hu"),
        ("Sandero", "BJI", "1", "Stepway TCe 100 ECO-G 100", 108, "WLTP", "dacia_hu"),
        ("Sandero", "BJI", "1", "Stepway TCe 110", 127, "WLTP", "dacia_hu"),
        ("Sandero", "BJI", "2", "TCe 100", 121, "WLTP", "dacia_ie"),
        ("Duster", "CMF-B", "1", "TCe 130", 123, "WLTP", "dacia_hu"),
        ("Duster", "CMF-B", "1", "TCe 100 ECO-G 100", 126, "WLTP", "dacia_hu"),
        ("Duster", "CMF-B", "1", "Hybrid 140", 113, "WLTP", "dacia_hu"),
        ("Jogger", "RJI", "1", "TCe 110", 136, "WLTP", "dacia_ch"),
        ("Jogger", "RJI", "1", "Hybrid 140", 112, "WLTP", "dacia_ch"),
    ],
}

# --- Green NCAP (programme environnemental d'Euro NCAP) : « Published CO2 » = valeur déclarée par le constructeur
# pour la voiture testée, lue sur la fiche technique de chaque essai. Le cycle n'est pas écrit sur la fiche :
# WLTP supposé pour les publications de 2021 (voitures Euro 6d / 6d-Temp) – à vérifier.
# Rattaché seulement quand la fiche donne la même motorisation (carburant, cylindrée, puissance) que la variante.
SOURCES.update({
    "greenncap_2021_02": ("Green NCAP, fiches techniques des essais publiés en 02/2021 (« Published CO2 ») – cycle à vérifier",
                          "https://movilidad.racc.es/wp-content/uploads/importfichas/fichasFundacion/Multimedia/1428327286681/blob/GreenNCAP_Datasheet_2021.pdf"),
    "greenncap_2021_09": ("Green NCAP, fiches techniques des essais publiés en 09/2021 (« Published CO2 ») – cycle à vérifier",
                          "https://movilidad.racc.es/wp-content/uploads/2021/10/GreenNCAP_oct2021_fichas.pdf"),
})
for _marque, _lignes in {
    "Audi": [("A3", "8Y", "1", "35 TFSI S tronic 150", 140, "WLTP", "greenncap_2021_02")],      # A3 Sportback 1.5 TSI 110 kW auto
    "BMW": [("Série 1", "F40", "1", "118i 140", 136, "WLTP", "greenncap_2021_02")],            # 118i 103 kW manuelle
    "Honda": [("Civic", "FK7", "1", "1.0 VTEC Turbo 126", 135, "WLTP", "greenncap_2021_02")],  # 1.0 Turbo 93 kW manuelle
    "Volkswagen": [("Golf", "Mk8", "1", "1.5 TSI 130", 122, "WLTP", "greenncap_2021_02")],     # 1.5 TSI 96 kW manuelle
    "Mazda": [("Mazda2", "DJ", "2", "1.5 e-Skyactiv-G 75", 121, "WLTP", "greenncap_2021_09")], # Skyactiv-G 55 kW manuelle
}.items():
    CO2.setdefault(_marque, []).extend(_lignes)

# Valeurs rapprochées des fichiers VCA (fichier généré) : ajoutées après les valeurs saisies ci-dessus,
# qui priment en cas de doublon.
from voiture.voiture_modele.data.co2_vca import CO2_VCA, SOURCES_VCA  # noqa: E402

SOURCES.update(SOURCES_VCA)

# Fiches de l'ADAC (fichier généré) : ne remplissent que les variantes sans autre source.
from voiture.voiture_modele.data.co2_adac import CO2_ADAC  # noqa: E402

# Fichiers officiels de l'ADEME (fichier généré) : idem, derrière l'ADAC.
from voiture.voiture_modele.data.co2_ademe import CO2_ADEME  # noqa: E402

# Voitures américaines (fueleconomy.gov, cycle EPA) : en dernier recours.
from voiture.voiture_modele.data.co2_epa import CO2_EPA  # noqa: E402
from voiture.voiture_modele.data.co2_rdw import CO2_RDW  # noqa: E402

ANNEE_WLTP = 2018
ANNEE_MINI = 1987      # variantes arrêtées avant cette année : non traitées


def _cle(texte):
    return " ".join(str(texte or "").lower().split())


def _index():
    index = {}
    for table in (CO2_EPA, CO2_RDW, CO2_ADEME, CO2_ADAC, CO2_VCA, CO2):   # CO2 en dernier : les valeurs saisies priment
        for marque, lignes in table.items():
            for modele, generation, phase, variante, co2, norme, _source in lignes:
                index[(_cle(marque), _cle(modele), _cle(generation), _cle(phase), _cle(variante))] = (int(co2), norme)
    return index


_INDEX = None


def est_electrique(d):
    """Variante 100 % électrique : une batterie et pas de réservoir de carburant."""
    return bool(d.get("batterie")) and not d.get("reservoir")


def co2_variante(marque, d):
    """(co2 g/km, norme) d'une ligne du référentiel (format MODELES) ; None si inconnu ou arrêtée avant ANNEE_MINI."""
    global _INDEX
    if not d.get("variante"):
        return None
    fin = d.get("annee_fin")
    if fin and fin < ANNEE_MINI:
        return None
    if _INDEX is None:
        _INDEX = _index()
    m, mo, v = _cle(marque), _cle(d.get("modele")), _cle(d.get("variante"))
    g, p = _cle(d.get("generation")), _cle(d.get("phase"))
    for cle in ((m, mo, g, p, v), (m, mo, g, "", v), (m, mo, "", "", v)):
        if cle in _INDEX:
            return _INDEX[cle]
    if est_electrique(d):
        debut = d.get("annee_debut") or 0
        return 0, ("WLTP" if debut >= ANNEE_WLTP or not fin or fin >= ANNEE_WLTP else "NEDC")
    return None


def couverture(modeles):
    """Bilan de couverture : {"total", "remplies", "par_marque": {marque: (remplies, total)}} depuis ANNEE_MINI."""
    total = remplies = 0
    par_marque = {}
    for marque, lignes in modeles.items():
        t = r = 0
        for d in lignes:
            if not d.get("variante") or (d.get("annee_fin") or 9999) < ANNEE_MINI:
                continue
            t += 1
            r += 1 if co2_variante(marque, d) else 0
        if t:
            par_marque[marque] = (r, t)
        total, remplies = total + t, remplies + r
    return {"total": total, "remplies": remplies, "par_marque": par_marque}
