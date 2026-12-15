"""
Tri des modèles pour les listes de choix : marque, modèle, génération (ordre chronologique), phase,
variante (nom sans la puissance), puissance.
Ex. Porsche 911 → générations G, 964, 993, 996, 997, 991, 992 → « Carrera 4 385 » avant « Carrera 4S 420 ».
"""
import re

RE_PUISSANCE = re.compile(r"\s*(\d{2,4})\s*$")
RE_MORCEAUX = re.compile(r"(\d+)")


def _naturel(texte):
    """« 911 GT3 » → clé où les nombres se comparent comme des nombres."""
    return tuple((0, int(m), "") if m.isdigit() else (1, 0, m) for m in RE_MORCEAUX.split((texte or "").casefold()) if m)


def puissance_variante(nom_variante):
    """Puissance en ch : dernier nombre du nom de variante (« Carrera 4S 420 » → 420)."""
    m = RE_PUISSANCE.search(nom_variante or "")
    return int(m.group(1)) if m else None


def variante_sans_puissance(nom_variante):
    return RE_PUISSANCE.sub("", nom_variante or "").strip()


def trier_modeles(modeles):
    """Liste triée : marque, modèle, génération (la plus ancienne d'abord), phase, variante, puissance."""
    modeles = list(modeles)
    debut_generation = {}
    for m in modeles:
        cle = (m.voiture_marque_id, (m.nom_modele or "").strip().casefold(), (m.generation or "").strip().casefold())
        annee = m.annee_debut or 9999
        debut_generation[cle] = min(debut_generation.get(cle, 9999), annee)

    def cle(m):
        marque = getattr(m.voiture_marque, "nom_marque", "") or ""
        g = (m.voiture_marque_id, (m.nom_modele or "").strip().casefold(), (m.generation or "").strip().casefold())
        p = puissance_variante(m.nom_variante)
        return (marque.casefold(), _naturel(m.nom_modele), debut_generation[g], _naturel(m.generation),
                _naturel(m.phase), _naturel(variante_sans_puissance(m.nom_variante)),
                p if p is not None else -1, m.annee_debut or 9999)

    return sorted(modeles, key=cle)
