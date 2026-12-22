"""
Taux de CO2 (g/km) des variantes du référentiel, depuis 2000.

    from voiture.voiture_modele.data.co2 import co2_variante
    co2_variante("Audi", ligne)  ->  (118, "WLTP")  ou  None

Norme : "WLTP" (valeurs mesurées depuis 2018) ou "NEDC" (valeurs d'homologation antérieures).
Les deux cycles ne sont pas comparables : une valeur NEDC est plus basse que la valeur WLTP
de la même voiture ; elle ne convient qu'aux barèmes de taxes de son époque.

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
}

CO2 = {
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

# Valeurs rapprochées des fichiers VCA (fichier généré) : ajoutées après les valeurs saisies ci-dessus,
# qui priment en cas de doublon.
from voiture.voiture_modele.data.co2_vca import CO2_VCA, SOURCES_VCA  # noqa: E402

SOURCES.update(SOURCES_VCA)

ANNEE_WLTP = 2018


def _cle(texte):
    return " ".join(str(texte or "").lower().split())


def _index():
    index = {}
    for table in (CO2_VCA, CO2):          # CO2 en dernier : les valeurs saisies priment
        for marque, lignes in table.items():
            for modele, generation, phase, variante, co2, norme, _source in lignes:
                index[(_cle(marque), _cle(modele), _cle(generation), _cle(phase), _cle(variante))] = (int(co2), norme)
    return index


_INDEX = None


def est_electrique(d):
    """Variante 100 % électrique : une batterie et pas de réservoir de carburant."""
    return bool(d.get("batterie")) and not d.get("reservoir")


def co2_variante(marque, d):
    """(co2 g/km, norme) d'une ligne du référentiel (format MODELES) ; None si inconnu ou avant 2000."""
    global _INDEX
    if not d.get("variante"):
        return None
    fin = d.get("annee_fin")
    if fin and fin < 2000:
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
    """Bilan de couverture : {"total", "remplies", "par_marque": {marque: (remplies, total)}} depuis 2000."""
    total = remplies = 0
    par_marque = {}
    for marque, lignes in modeles.items():
        t = r = 0
        for d in lignes:
            if not d.get("variante") or (d.get("annee_fin") or 9999) < 2000:
                continue
            t += 1
            r += 1 if co2_variante(marque, d) else 0
        if t:
            par_marque[marque] = (r, t)
        total, remplies = total + t, remplies + r
    return {"total": total, "remplies": remplies, "par_marque": par_marque}
