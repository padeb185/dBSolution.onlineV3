"""
Couples de serrage du moteur : organes proposés selon la distribution (courroie / chaîne), valeur par défaut
des bougies (25 Nm), lignes en base pour un motoriste + code moteur, présentation par organe et par étape.
"""
from collections import OrderedDict
from decimal import Decimal

from .models import CoupleSerrage, OrganeSerrage, TypeDistribution

ORDRE = [o.value for o in OrganeSerrage]
COURROIE_SEULEMENT = {"GALET_TENDEUR", "GALET_ENROULEUR"}
CHAINE_SEULEMENT = {"TENDEUR_CHAINE", "GUIDES_CHAINE"}
# Valeur proposée tant que rien n'est saisi (à vérifier dans la documentation du constructeur) :
# bougies d'allumage 25 Nm (moteur essence / gaz) ; pas de valeur pour les bougies de préchauffage diesel.
DEFAUTS = {"BOUGIES": {"couple": Decimal("25"), "unite": "NM"}}


def defauts(moteur):
    return {} if getattr(moteur, "carburant", "") == "DSL" else DEFAUTS


def organes_proposes(moteur):
    """Organes à renseigner pour ce moteur : la courroie et la chaîne ne sont proposées que si elles existent."""
    distribution = getattr(moteur, "distribution", "")
    electrique = getattr(moteur, "carburant", "") == "ELEC"
    res = []
    for o in ORDRE:
        if o == "AUTRE":
            continue
        if o in COURROIE_SEULEMENT and distribution == TypeDistribution.CHAINE:
            continue
        if o in CHAINE_SEULEMENT and distribution == TypeDistribution.COURROIE:
            continue
        if o in ("BOUGIES",) and electrique:
            continue
        res.append(o)
    return res


def lignes_du_moteur(moteur):
    qs = CoupleSerrage.objects.filter(motoriste__iexact=" ".join((moteur.motoriste or "").split()),
                                      code_moteur__iexact=(moteur.code_moteur or "").strip())
    return sorted(qs, key=lambda c: (ORDRE.index(c.organe) if c.organe in ORDRE else 99, c.precision, c.etape))


def tableau(moteur):
    """[(libellé de l'organe, précision, [étapes], remarques, source)] dans l'ordre logique du moteur."""
    groupes = OrderedDict()
    for c in lignes_du_moteur(moteur):
        g = groupes.setdefault((c.organe, c.precision), {"organe": c.get_organe_display(), "precision": c.precision,
                                                         "etapes": [], "remarques": [], "sources": set()})
        g["etapes"].append(c)
        if c.remarque and c.remarque not in g["remarques"]:
            g["remarques"].append(c.remarque)
        if c.source:
            g["sources"].add(c.source)
    return list(groupes.values())
