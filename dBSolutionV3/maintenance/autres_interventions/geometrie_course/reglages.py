"""
Réglages ingénieur : comparaison, sur une même page, de toutes les fiches de
géométrie course d'un véhicule (Réglage ingénieur 1, 2, 3…).

Chaque fiche porte un numéro « Géo n » : sa position chronologique parmi les
géométries course du véhicule (ordre de création).
"""
from django.utils import formats
from django.utils.translation import gettext_lazy as _

from .models import GeometrieCourse

COINS_4 = ("avg", "avd", "arg", "ard")
COINS_AV = ("avg", "avd")

# (titre de section, liste de champs du modèle)
SECTIONS = [
    (_("Configuration du réglage"), [
        "carburant_litres", "lest_kg", "lest_position", "lest_position_detail",
        "aileron_trou_x", "aileron_trous_x", "aileron_trou_y", "aileron_trous_y", "aileron_inclinaison",
    ]),
    (_("Lieu et conditions météo"), [
        "type_epreuve", "circuit", "rallye_pays", "rallye", "lieu_autre", "speciale",
        "etat_piste", "temperature_air", "temperature_piste", "humidite", "vent_vitesse", "vent_direction",
    ]),
    (_("Pilote et conditions"), [
        "kilometrage_geometrie", "ingenieur", "poids_pilote", "pesee_avec_pilote",
    ]),
    (_("Hauteur de caisse cible (mm)"),
        ["moyen_mesure_hauteur", "point_mesure_hauteur"]
        + [f"hauteur_cible_{c}" for c in COINS_4]),
    (_("Carrossage cible (°)"), [f"carrossage_cible_{c}" for c in COINS_4]),
    (_("Chasse cible (°)"), [f"chasse_cible_{c}" for c in COINS_AV]),
    (_("Pincement cible"),
        ["unite_pincement"] + [f"pincement_cible_{c}" for c in COINS_4]),
    (_("Amortisseurs (clics)"),
        ["amortisseur_marque", "amortisseur_modele", "reference_clics"]
        + [f"compression_clics_{c}" for c in COINS_4]
        + [f"compression_hv_clics_{c}" for c in COINS_4]
        + [f"detente_clics_{c}" for c in COINS_4]),
    (_("Ressorts et barres anti-roulis"), [
        f"{champ}_{essieu}"
        for essieu in ("av", "ar")
        for champ in (
            "ressort_type", "ressort_marque", "ressort_raideur", "ressort_longueur",
            "ressort_rappel_type", "ressort_rappel_raideur", "ressort_rappel_longueur",
            "barre_antiroulis",
        )
    ]),
    (_("Pressions à froid (bar)"), [f"pression_froid_{c}" for c in COINS_4]),
    (_("Cross et rapports de levier"),
        ["cross_diagonale", "cross_cible", "rapport_levier_av", "rapport_levier_ar"]),
    (_("Remarques"), ["remarques"]),
]

# Valeurs par défaut qui signifient « non renseigné »
VALEURS_VIDES = {"", None, "CHOISIR"}


def geos_du_vehicule(queryset, exemplaire_id):
    """Géométries course du véhicule, dans l'ordre chronologique."""
    return queryset.filter(voiture_exemplaire_id=exemplaire_id).order_by("id")


def numero_geo(geo):
    """Numéro « Géo n » d'une fiche : rang parmi les géos du même véhicule."""
    return GeometrieCourse.objects.filter(
        voiture_exemplaire_id=geo.voiture_exemplaire_id, id__lte=geo.id
    ).count()


def valeur_affichee(geo, champ):
    """Valeur lisible d'un champ (libellé des choix, nombres localisés)."""
    brut = getattr(geo, champ)
    if brut in VALEURS_VIDES:
        return ""
    field = GeometrieCourse._meta.get_field(champ)
    if field.choices:
        return str(getattr(geo, f"get_{champ}_display")())
    if isinstance(brut, bool):
        return str(_("Oui") if brut else _("Non"))
    if isinstance(brut, (int, float)) or hasattr(brut, "quantize"):
        return formats.number_format(brut, use_l10n=True)
    return str(brut)


def tableau_reglages(geos):
    """
    Construit le tableau de comparaison.
    Renvoie une liste de sections : {"titre", "lignes": [{"libelle", "cellules"}]},
    chaque cellule étant {"valeur", "change"} ; « change » est vrai si la valeur
    diffère de la colonne précédente. Les lignes vides partout sont omises.
    """
    geos = list(geos)
    sections = []
    for titre, champs in SECTIONS:
        lignes = []
        for champ in champs:
            valeurs = [valeur_affichee(g, champ) for g in geos]
            if not any(valeurs):
                continue
            cellules = []
            for i, v in enumerate(valeurs):
                change = i > 0 and v != valeurs[i - 1]
                cellules.append({"valeur": v, "change": change})
            libelle = GeometrieCourse._meta.get_field(champ).verbose_name
            lignes.append({"champ": champ, "libelle": libelle, "cellules": cellules})
        if lignes:
            sections.append({"titre": titre, "lignes": lignes})
    return sections


# ---------------------------------------------------------------------------
# PDF « réglages ingénieur »
# ---------------------------------------------------------------------------
COLONNES_PAR_PAGE = 6
UNITES_PINCEMENT = {"DEGRES": "°", "MINUTES": "′", "MM": "mm"}


def vue_reglage(geo):
    """Schéma vue de dessus des cibles ingénieur d'un réglage."""
    from maintenance.rapport_pdf import nombre, signe, vue_dessus

    unite = UNITES_PINCEMENT.get(geo.unite_pincement, "")
    coins = {}
    for c in COINS_4:
        lignes = [
            (_("Hauteur cible"), nombre(getattr(geo, f"hauteur_cible_{c}"), 1, "mm"), ""),
            (_("Carrossage cible"), signe(getattr(geo, f"carrossage_cible_{c}")), ""),
        ]
        if c in COINS_AV:
            lignes.append((_("Chasse cible"), nombre(getattr(geo, f"chasse_cible_{c}"), 2, "°"), ""))
        pinc = getattr(geo, f"pincement_cible_{c}")
        lignes.append((_("Pincement cible"), signe(pinc, 2, unite) if unite in ("°", "′") else nombre(pinc, 2, unite), ""))
        lignes.append((_("Pression à froid"), nombre(getattr(geo, f"pression_froid_{c}"), 2, "bar"), ""))
        comp, det = getattr(geo, f"compression_clics_{c}"), getattr(geo, f"detente_clics_{c}")
        lignes.append((_("Clics compr. / détente"),
                       f"{comp if comp is not None else '—'} / {det if det is not None else '—'}", "bleu"))
        coins[c] = lignes
    centre_av = [str(_("Barre AV")) + " : " + (valeur_affichee(geo, "barre_antiroulis_av") or "—")]
    centre_ar = [str(_("Barre AR")) + " : " + (valeur_affichee(geo, "barre_antiroulis_ar") or "—")]
    if geo.cross_cible is not None:
        centre_ar.append(str(_("Cross cible")) + " : " + nombre(geo.cross_cible, 1, "%"))
    return vue_dessus(coins, centre_av, centre_ar)


def pages_reglages(geos):
    """Découpe le tableau de comparaison en blocs de COLONNES_PAR_PAGE réglages."""
    geos = list(geos)
    sections = tableau_reglages(geos)
    blocs = []
    for debut in range(0, len(geos), COLONNES_PAR_PAGE):
        fin = debut + COLONNES_PAR_PAGE
        colonnes = [{"numero": i + 1, "geo": g} for i, g in enumerate(geos[debut:fin], start=debut)]
        secs = []
        for s in sections:
            lignes = [{"champ": l["champ"], "libelle": l["libelle"], "cellules": l["cellules"][debut:fin]}
                      for l in s["lignes"] if any(c["valeur"] for c in l["cellules"][debut:fin])]
            if lignes:
                secs.append({"titre": s["titre"], "lignes": lignes})
        blocs.append({"colonnes": colonnes, "sections": secs})
    return blocs


# ---------------------------------------------------------------------------
# Filtre par lieu (circuit / rallye) de la page « réglages ingénieur »
# ---------------------------------------------------------------------------
def cle_lieu(geo):
    """Clé du lieu d'un réglage : « c:spa_francorchamps », « r:ypres », « a:<texte> » ou ''."""
    if geo.circuit and geo.circuit != "autre":
        return f"c:{geo.circuit}"
    if geo.rallye and geo.rallye != "autre":
        return f"r:{geo.rallye}"
    if geo.lieu_autre:
        return f"a:{geo.lieu_autre.strip().casefold()}"
    return ""


def lieux_des_reglages(geos):
    """[(clé, libellé, nombre de réglages)] des lieux présents, triés par libellé."""
    vus = {}
    for g in geos:
        cle = cle_lieu(g)
        if not cle:
            continue
        libelle = g.lieu_affiche.split(" – ")[0] if g.speciale else g.lieu_affiche
        n = vus.get(cle, (libelle, 0))[1]
        vus[cle] = (libelle, n + 1)
    return sorted(((k, l, n) for k, (l, n) in vus.items()), key=lambda x: str(x[1]).casefold())
