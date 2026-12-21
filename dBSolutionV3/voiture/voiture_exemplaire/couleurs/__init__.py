# -*- coding: utf-8 -*-
"""
Couleurs de carrosserie d'origine : code peinture constructeur, nom officiel, teinte (classement CarsCosts :
gris, gris anthracite, vert, vert bouteille…) et finition, par marque / modèle / génération / phase / version.

Les codes et noms officiels proviennent des documents des constructeurs (manuels d'atelier, guides de
réparation carrosserie, étiquettes) ; une valeur incertaine porte une mention « À vérifier ».
La teinte est un classement CarsCosts déduit du nom officiel, pour la recherche et les filtres.
Chaque marque a son fichier (tesla.py…) qui fournit une liste COULEURS.
"""
import re
from dataclasses import dataclass, field

from django.utils.translation import gettext_lazy as _

# Teintes : code → (libellé, couleur d'aperçu)
TEINTES = {
    "blanc": (_("Blanc"), "#f8f8f6"),
    "blanc_nacre": (_("Blanc nacré"), "#f3f0e8"),
    "creme": (_("Crème / ivoire"), "#efe6cf"),
    "beige": (_("Beige"), "#d8c7a3"),
    "argent": (_("Argent"), "#c4c7cb"),
    "gris_clair": (_("Gris clair"), "#b9bcbf"),
    "gris": (_("Gris"), "#8e9296"),
    "gris_anthracite": (_("Gris anthracite"), "#3f4246"),
    "noir": (_("Noir"), "#141414"),
    "bleu_clair": (_("Bleu clair"), "#8fb4d6"),
    "bleu": (_("Bleu"), "#2f62a8"),
    "bleu_fonce": (_("Bleu foncé"), "#1c2c55"),
    "turquoise": (_("Turquoise"), "#2aa3a1"),
    "vert_clair": (_("Vert clair"), "#8fbf6a"),
    "vert": (_("Vert"), "#3a7d44"),
    "vert_olive": (_("Vert olive"), "#6b6b3a"),
    "vert_bouteille": (_("Vert bouteille"), "#1f3d2b"),
    "jaune": (_("Jaune"), "#f2c94c"),
    "orange": (_("Orange"), "#e8782a"),
    "rouge": (_("Rouge"), "#c1272d"),
    "rouge_fonce": (_("Rouge foncé / bordeaux"), "#6d1a24"),
    "rose": (_("Rose"), "#e59ab5"),
    "violet": (_("Violet"), "#5e3a7d"),
    "marron": (_("Marron / brun"), "#5b3a29"),
    "bronze": (_("Bronze / cuivre"), "#9c6b3c"),
    "or": (_("Or"), "#c9a74a"),
    "autre": (_("Autre / bicolore"), "#999999"),
}
CHOIX_TEINTES = [(cle, lib) for cle, (lib, _hex) in TEINTES.items()]

FINITIONS = {
    "unie": _("Unie (opaque)"),
    "metallisee": _("Métallisée"),
    "nacree": _("Nacrée"),
    "tricouche": _("Tricouche (métallisée ou nacrée)"),
    "quadricouche": _("Quadricouche"),
    "mate": _("Mate"),
    "speciale": _("Spéciale"),
    "non_precisee": _("Non précisée"),
}


@dataclass
class Cible:
    """Modèles concernés : modèle obligatoire ; génération (vide : toutes, tri par années), phase et versions facultatives."""
    modele: str
    generation: str
    phase: str = ""
    variantes: str = ""
    exclure: str = ""


@dataclass
class Couleur:
    marque: str
    code: str
    nom: str                       # nom officiel (tel que publié par le constructeur)
    teinte: str                    # clé de TEINTES
    finition: str                  # clé de FINITIONS
    cibles: list
    source: str
    annees: tuple = (None, None)   # années de disponibilité (incluses), si connues
    autres_noms: str = ""          # autres appellations du même code
    remarques: str = ""
    a_verifier: list = field(default_factory=list)

    @property
    def teinte_libelle(self):
        return TEINTES.get(self.teinte, TEINTES["autre"])[0]

    @property
    def apercu(self):
        return TEINTES.get(self.teinte, TEINTES["autre"])[1]

    @property
    def finition_libelle(self):
        return FINITIONS.get(self.finition, self.finition)


def _toutes():
    from . import audi, suzuki, nissan, volvo, opel, fiat, dacia, citroen, renault, peugeot, mercedes, skoda, seat_cupra, bmw, brochures_us, mini, volkswagen, camaro_charger, jeep_gladiator_gc, coreennes_mazda, corvette_jeep, ford, honda, lexus, porsche, porsche_brochures, porsche_configurateur, subaru, tesla, toyota, us_2000, allemandes_2000, allemandes_1980, autres_1980, autres_2000, avant_1980, avant_1980_marques, avant_1950, avant_1950_gm, annees_1950_1979, annees_1980_2000, annees_2010_plus
    base = [*tesla.COULEURS, *subaru.COULEURS, *porsche.COULEURS, *porsche_brochures.COULEURS,
            *porsche_configurateur.COULEURS, *toyota.COULEURS, *honda.COULEURS, *lexus.COULEURS,
            *coreennes_mazda.COULEURS, *ford.COULEURS,
            *corvette_jeep.COULEURS, *camaro_charger.COULEURS,
            *jeep_gladiator_gc.COULEURS, *brochures_us.COULEURS,
            *bmw.COULEURS, *mini.COULEURS, *volkswagen.COULEURS, *audi.COULEURS, *skoda.COULEURS, *seat_cupra.COULEURS, *mercedes.COULEURS, *peugeot.COULEURS, *renault.COULEURS, *citroen.COULEURS, *dacia.COULEURS, *fiat.COULEURS, *opel.COULEURS, *volvo.COULEURS, *nissan.COULEURS, *suzuki.COULEURS, *us_2000.COULEURS, *allemandes_2000.COULEURS, *allemandes_1980.COULEURS, *autres_1980.COULEURS, *autres_2000.COULEURS, *avant_1980.COULEURS, *avant_1980_marques.COULEURS, *avant_1950.COULEURS, *avant_1950_gm.COULEURS, *annees_1950_1979.COULEURS, *annees_1980_2000.COULEURS, *annees_2010_plus.COULEURS]
    from . import rebadges
    sport = rebadges.sportives(base)
    opc = [c for c in sport if _norm(c.marque) == "opel opc"]  # OPC dérivées → VXR/GSi Vauxhall
    tout = base + rebadges.vauxhall(base + opc) + rebadges.holden(base) + sport
    tout = tout + rebadges.jumelles(tout)
    return _dedoublonner(tout + rebadges.phases_voisines(tout))


def _norm(x):
    return re.sub(r"\s+", " ", str(x or "")).strip().casefold()


def _annees_compatibles(c, modele):
    a, b = c.annees
    debut, fin = getattr(modele, "annee_debut", None), getattr(modele, "annee_fin", None)
    if a and fin and fin < a:
        return False
    if b and debut and debut > b:
        return False
    return True


def cible_correspond(cible, modele):
    if _norm(cible.modele) != _norm(modele.nom_modele):
        return False
    if cible.generation and _norm(cible.generation) != _norm(modele.generation):
        return False
    if cible.phase and _norm(cible.phase) != _norm(getattr(modele, "phase", "")):
        return False
    variante = modele.nom_variante or ""
    if cible.variantes and not re.search(cible.variantes, variante, re.I):
        return False
    if cible.exclure and re.search(cible.exclure, variante, re.I):
        return False
    return True


def correspond(c, modele):
    if modele is None:
        return False
    marque = _norm(getattr(getattr(modele, "voiture_marque", None), "nom_marque", ""))
    if _norm(c.marque) != marque:
        return False
    return any(cible_correspond(t, modele) for t in c.cibles) and _annees_compatibles(c, modele)


def chercher(modele):
    """Couleurs d'origine d'un VoitureModele, triées par teinte puis par nom."""
    ordre = list(TEINTES)
    res = [c for c in _toutes() if correspond(c, modele)]
    return sorted(res, key=lambda c: (ordre.index(c.teinte) if c.teinte in ordre else 99, c.nom))


def nom_traduit(c, langue=None):
    """Nom dans la langue de l'interface, vide s'il est identique au nom officiel."""
    from django.utils.translation import get_language
    from .traduction import traduction_utile
    return traduction_utile(c.nom, langue or get_language())


def en_json(c, langue=None):
    return {"marque": c.marque, "code": c.code, "nom": c.nom, "nom_traduit": nom_traduit(c, langue), "autres_noms": c.autres_noms,
            "teinte": c.teinte, "teinte_libelle": str(c.teinte_libelle), "apercu": c.apercu,
            "finition": c.finition, "finition_libelle": str(c.finition_libelle),
            "annees": list(c.annees), "remarques": c.remarques, "a_verifier": list(c.a_verifier), "source": c.source}


def _dedoublonner(couleurs):
    """Retire les doublons : même marque, modèle, génération, phase et code (ou nom sans code), années qui se recouvrent.
    La teinte gardée est celle de la source la plus sûre (sans « à vérifier »), puis la première rencontrée."""
    from dataclasses import replace
    def cle_teinte(c):
        code = (c.code or "").strip().upper()
        return code if code else _norm(c.nom)
    def recouvre(a, b):
        a0, a1 = (a or (None, None)); b0, b1 = (b or (None, None))
        return (a0 is None or b1 is None or a0 <= b1) and (b0 is None or a1 is None or b0 <= a1)
    ordre = sorted(range(len(couleurs)), key=lambda i: (1 if couleurs[i].a_verifier else 0, i))
    vus = {}
    retirer = {}
    for i in ordre:
        c = couleurs[i]
        for t in c.cibles:
            k = (_norm(c.marque), _norm(t.modele), _norm(t.generation), t.phase or "", cle_teinte(c))
            if any(recouvre(c.annees, a) for a in vus.get(k, ())):
                retirer.setdefault(i, set()).add(id(t))
            else:
                vus.setdefault(k, []).append(c.annees)
    out = []
    for i, c in enumerate(couleurs):
        if i in retirer:
            cibles = [t for t in c.cibles if id(t) not in retirer[i]]
            if not cibles:
                continue
            c = replace(c, cibles=cibles)
        out.append(c)
    return out
