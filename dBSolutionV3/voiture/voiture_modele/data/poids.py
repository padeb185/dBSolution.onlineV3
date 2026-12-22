"""
Poids (masse à vide, kg) des variantes du référentiel : sert au calcul des taxes (simulateur d'achat).

    from voiture.voiture_modele.data.poids import poids_variante
    poids_variante("Toyota", ligne)  ->  1286  ou  None

Valeurs sourcées, saisies par marque dans POIDS :
    "Marque": [(modele, generation, phase, variante, poids_kg, source), ...]
generation / phase : "" pour « toutes ». source : clé de SOURCES.
Quand le document donne une fourchette (selon l'équipement), la valeur retenue est la plus basse :
celle de la version de base. La masse d'une voiture précise figure sur son certificat de conformité
(masse en ordre de marche) et prime toujours ; elle peut dépasser cette valeur de plusieurs dizaines de kilos.
Aucune valeur n'est estimée : une variante sans source reste vide.

Chargement : python manage.py populate_voitures --all   (champ poids_kg).
"""

SOURCES = {
    "toyota_ch_ycross": ("Toyota Suisse, liste de prix Yaris Cross, valable dès le 01.05.2026 (Leergewicht 1'286 – 1'312 kg, traction)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Yaris_Cross_de_05.pdf"),
    "toyota_ch_ccross": ("Toyota Suisse, liste de prix Corolla Cross, valable dès le 01.05.2025 (Leergewicht 2.0 : 1'514 – 1'619 kg, traction et intégrale confondues)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/preislisten/PL_Corolla_Cross_de.pdf"),
    "toyota_ch_rav4": ("Toyota Suisse, liste de prix RAV4, valable dès le 27.07.2026 (Leergewicht par transmission)",
                       "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_RAV4_HEV_PHEV_de_07.pdf"),
}

POIDS = {
    "Toyota": [
        ("Yaris Cross", "XP210", "2", "1.5 Hybrid 116", 1286, "toyota_ch_ycross"),
        ("Corolla Cross", "XG10", "1", "2.0 Hybrid 197", 1514, "toyota_ch_ccross"),
        ("RAV4", "XA60", "1", "2.5 Hybrid 185", 1709, "toyota_ch_rav4"),
        ("RAV4", "XA60", "1", "2.5 Hybrid AWD-i 194", 1775, "toyota_ch_rav4"),
    ],
}


def _cle(texte):
    return " ".join(str(texte or "").lower().split())


_INDEX = None


def _index():
    index = {}
    for marque, lignes in POIDS.items():
        for modele, generation, phase, variante, kg, _source in lignes:
            index[(_cle(marque), _cle(modele), _cle(generation), _cle(phase), _cle(variante))] = int(kg)
    return index


def poids_variante(marque, d):
    """Poids en kg d'une ligne du référentiel (format MODELES) ; None si inconnu."""
    global _INDEX
    if not d.get("variante"):
        return None
    if _INDEX is None:
        _INDEX = _index()
    m, mo, v = _cle(marque), _cle(d.get("modele")), _cle(d.get("variante"))
    g, p = _cle(d.get("generation")), _cle(d.get("phase"))
    for cle in ((m, mo, g, p, v), (m, mo, g, "", v), (m, mo, "", "", v)):
        if cle in _INDEX:
            return _INDEX[cle]
    return None


def couverture(modeles):
    """(variantes avec poids, variantes) du référentiel."""
    total = remplies = 0
    for marque, lignes in modeles.items():
        for d in lignes:
            if d.get("variante"):
                total += 1
                remplies += 1 if poids_variante(marque, d) else 0
    return remplies, total
