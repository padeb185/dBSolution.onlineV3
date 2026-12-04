"""
Référentiel véhicules pour la création d'un véhicule dans l'application, page par page :
marque → modèle → génération (et phase) → variante (motorisation).

Source : le référentiel de dBSolution (voiture_marque, voiture_modele, voiture_moteur) du schéma des
particuliers (chargé par « python manage.py peupler_referentiel »). Une marque absente du référentiel est
reprise du catalogue de l'application (particulier/donnees/marques_modeles.json) : les modèles sont groupés
par nom de base (« Série 3 (E46) » → modèle « Série 3 », génération « E46 ») et les versions servent de variantes.

Variante choisie : marque, modèle, version (« E46 Ph.2 – 320d 150 »), puissance, énergie et année de début
préremplies dans le formulaire du véhicule ; la saisie reste libre.
"""
import re
from collections import OrderedDict

from django.db.models import Count, Max, Min

from .catalogue import catalogue

ENERGIE_CARBURANT = {"ESS": "essence", "DSL": "diesel", "ELEC": "electrique", "CNG": "gnc", "LPG": "gpl"}
BATTERIE_PHEV_KWH = 5            # batterie à partir de laquelle un hybride est rechargeable
_PAREN = re.compile(r"^(.*?)\s*\((.+)\)\s*$")
_PERIODE = re.compile(r"^(\d{4})(?:-(\d{4})?)?$")


def _cle(texte):
    from .catalogue import cle_alpha
    return cle_alpha(texte)


# ------------------------------------------------------------------ Référentiel dBSolution
def _modeles_ref():
    from voiture.voiture_modele.models import VoitureModele
    return VoitureModele.objects.select_related("voiture_marque")


def _marque_ref(nom):
    from voiture.voiture_marque.models import VoitureMarque
    return VoitureMarque.objects.filter(nom_marque__iexact=(nom or "").strip()).first()


def _annees(debut, fin, en_production):
    return {"annee_debut": debut, "annee_fin": None if en_production else fin}


def _cle_generation(generation, phase):
    return f"{generation or ''}|{phase or ''}"


def energie_variante(modele, moteurs):
    """Énergie de l'application (essence, diesel, hybride, phev, electrique, gpl, gnc) d'une variante."""
    carburants = {m.carburant for m in moteurs}
    types = {m.type_moteur for m in moteurs}
    thermique = carburants - {"ELEC", "H2"}
    hybride = bool(types & {"HYB_E", "HYB_TE"}) or ("ELEC" in carburants and thermique)
    if hybride:
        return "phev" if (modele.capacite_batterie or 0) >= BATTERIE_PHEV_KWH else "hybride"
    if carburants == {"ELEC"} or (not thermique and modele.capacite_batterie):
        return "electrique"
    for code in ("DSL", "LPG", "CNG", "ESS"):
        if code in carburants:
            return ENERGIE_CARBURANT[code]
    return None


def puissance_variante(modele, moteurs):
    """Puissance en ch : celle du moteur thermique (ou électrique seul), sinon le nombre final du nom
    de la variante (« 1.6 GTI 105 »)."""
    thermiques = [m.puissance_ch for m in moteurs if m.puissance_ch and m.carburant not in ("ELEC",)]
    electriques = [m.puissance_ch for m in moteurs if m.puissance_ch and m.carburant == "ELEC"]
    if thermiques:
        return max(thermiques)
    if electriques:
        return sum(electriques)
    m = re.search(r"(\d{2,4})\s*(?:ch|cv|ps)?\s*$", modele.nom_variante or "", re.I)
    if m and 30 <= int(m.group(1)) <= 2000:
        return int(m.group(1))
    return None


# ------------------------------------------------------------------ Catalogue de l'application (repli)
def _catalogue_marque(nom):
    marques = catalogue()["marques"]
    for m, modeles in marques.items():
        if _cle(m) == _cle(nom):
            return m, modeles
    return None, {}


def _decouper(nom_modele):
    """« Série 3 (E46) » → (« Série 3 », « E46 ») ; « 911 (992.1, 2019-2024) » → (« 911 », « 992.1, 2019-2024 »)."""
    m = _PAREN.match(nom_modele)
    return (m.group(1).strip(), m.group(2).strip()) if m else (nom_modele.strip(), "")


def _periode(versions):
    debuts, fins, ouverte = [], [], False
    for v in versions:
        p = v[3] if len(v) > 3 and v[3] else ""
        m = _PERIODE.match(str(p))
        if not m:
            continue
        debuts.append(int(m.group(1)))
        if m.group(2):
            fins.append(int(m.group(2)))
        elif "-" in p:
            ouverte = True
    return (min(debuts) if debuts else None, None if ouverte or not fins else max(fins))


def _cat_modeles(modeles):
    groupes = OrderedDict()
    for nom, versions in modeles.items():
        base, generation = _decouper(nom)
        groupes.setdefault(base, []).append((nom, generation, versions if isinstance(versions, list) else []))
    return groupes


# ------------------------------------------------------------------ Pages
def marques():
    """[{nom, nb_modeles, source}] : marques du référentiel ayant des modèles, puis celles du catalogue seul."""
    from voiture.voiture_marque.models import VoitureMarque
    res, vus = [], set()
    for m in (VoitureMarque.objects.annotate(nb=Count("modeles__nom_modele", distinct=True))
              .filter(nb__gt=0).order_by("nom_marque")):
        res.append({"nom": m.nom_marque, "nb_modeles": m.nb, "source": "referentiel"})
        vus.add(_cle(m.nom_marque))
    for nom, modeles in catalogue()["marques"].items():
        if _cle(nom) not in vus and modeles:
            res.append({"nom": nom, "nb_modeles": len(_cat_modeles(modeles)), "source": "catalogue"})
    res.sort(key=lambda x: _cle(x["nom"]))
    return res


def modeles(nom_marque):
    """[{nom, annee_debut, annee_fin, nb_generations}] de la marque."""
    marque = _marque_ref(nom_marque)
    if marque and marque.modeles.exists():
        res = []
        lignes = (marque.modeles.values("nom_modele")
                  .annotate(debut=Min("annee_debut"), fin=Max("annee_fin"),
                            nb=Count("id"), sans_fin=Count("id", filter=_q_sans_fin()))
                  .order_by("nom_modele"))
        for l in lignes:
            gens = marque.modeles.filter(nom_modele=l["nom_modele"]).values("generation", "phase").distinct().count()
            res.append({"nom": l["nom_modele"], **_annees(l["debut"], l["fin"], l["sans_fin"] > 0 and l["debut"]),
                        "nb_generations": gens, "nb_variantes": l["nb"]})
        return {"marque": marque.nom_marque, "source": "referentiel", "elements": _par_annee(res)}
    nom, cat = _catalogue_marque(nom_marque)
    res = []
    for base, entrees in _cat_modeles(cat).items():
        periodes = [_periode(v) for _n, _g, v in entrees]
        debuts = [d for d, _f in periodes if d]
        fins = [f for _d, f in periodes]
        res.append({"nom": base, "annee_debut": min(debuts) if debuts else None,
                    "annee_fin": None if (not fins or None in fins) else max(fins),
                    "nb_generations": len(entrees), "nb_variantes": sum(len(v) for _n, _g, v in entrees)})
    return {"marque": nom or nom_marque, "source": "catalogue", "elements": _par_annee(res)}


def _q_sans_fin():
    from django.db.models import Q
    return Q(annee_fin__isnull=True)


def _par_annee(res):
    """Modèles par ordre alphabétique (sans accents ni majuscules) ; à nom égal, les plus récents d'abord."""
    return sorted(res, key=lambda x: (_cle(x["nom"]), -(x["annee_debut"] or 0)))


def generations(nom_marque, nom_modele):
    """[{cle, generation, phase, libelle, annee_debut, annee_fin, nb_variantes}] du modèle, les plus récentes d'abord."""
    marque = _marque_ref(nom_marque)
    if marque and marque.modeles.filter(nom_modele=nom_modele).exists():
        res = []
        lignes = (marque.modeles.filter(nom_modele=nom_modele).values("generation", "phase")
                  .annotate(debut=Min("annee_debut"), fin=Max("annee_fin"), nb=Count("id"),
                            sans_fin=Count("id", filter=_q_sans_fin())))
        for l in lignes:
            libelle = " ".join(x for x in (l["generation"], l["phase"] and f"Ph.{l['phase']}") if x)
            res.append({"cle": _cle_generation(l["generation"], l["phase"]), "generation": l["generation"] or "",
                        "phase": l["phase"] or "", "libelle": libelle or nom_modele,
                        **_annees(l["debut"], l["fin"], l["sans_fin"] > 0 and l["debut"]),
                        "nb_variantes": l["nb"]})
        res.sort(key=lambda x: (-(x["annee_debut"] or 0), x["libelle"]), reverse=False)
        return {"source": "referentiel", "elements": res}
    _nom, cat = _catalogue_marque(nom_marque)
    entrees = _cat_modeles(cat).get(nom_modele) or []
    res = []
    for nom, generation, versions in entrees:
        debut, fin = _periode(versions)
        res.append({"cle": nom, "generation": generation, "phase": "", "libelle": generation or nom,
                    "annee_debut": debut, "annee_fin": fin, "nb_variantes": len(versions)})
    # Modèle sans génération ni période (gamme actuelle) d'abord, puis les plus récentes
    res.sort(key=lambda x: -(x["annee_debut"] or (9999 if not x["generation"] else 0)))
    return {"source": "catalogue", "elements": res}


def _courroie(moteurs):
    """Distribution du moteur thermique et préconisation constructeur de la courroie (km, années)."""
    thermiques = [mo for mo in moteurs if (mo.carburant or "") != "ELEC"]
    if not thermiques:
        return {"distribution": "AUCUNE" if moteurs else "", "courroie_km": None, "courroie_ans": None}
    mo = thermiques[0]
    km, ans = mo.remplacement_courroie() if hasattr(mo, "remplacement_courroie") else (None, None)
    return {"distribution": "" if mo.distribution == "NC" else (mo.distribution or ""), "courroie_km": km, "courroie_ans": ans}


def variantes(nom_marque, nom_modele, cle):
    """Variantes (motorisations) d'une génération : libellé, puissance, énergie, années, portes, places,
    réservoir, batterie ; « version » = texte proposé pour le champ Version du véhicule."""
    marque = _marque_ref(nom_marque)
    if marque and marque.modeles.filter(nom_modele=nom_modele).exists():
        generation, _sep, phase = (cle or "|").partition("|")
        qs = marque.modeles.filter(nom_modele=nom_modele).prefetch_related("moteurs")
        qs = qs.filter(generation=generation) if generation else qs.filter(generation__isnull=True) | qs.filter(generation="")
        qs = qs.filter(phase=phase) if phase else qs.filter(phase__isnull=True) | qs.filter(phase="")
        res = []
        for m in qs.order_by("nom_variante"):
            moteurs = list(m.moteurs.all())
            gen = " ".join(x for x in (m.generation, m.phase and f"Ph.{m.phase}") if x)
            variante = m.nom_variante or ""
            res.append({
                "id": str(m.pk), "libelle": variante or gen or nom_modele,
                "version": " – ".join(x for x in (gen, variante) if x),
                "puissance_ch": puissance_variante(m, moteurs), "energie": energie_variante(m, moteurs),
                "annee_debut": m.annee_debut, "annee_fin": m.annee_fin,
                "mois_debut": m.mois_debut, "mois_fin": m.mois_fin,
                "portes": m.nombre_portes, "places": m.nbre_places,
                "reservoir": float(m.taille_reservoir) if m.taille_reservoir else None,
                "batterie": m.capacite_batterie,
                "moteurs": [" ".join(str(x) for x in (mo.motoriste, mo.code_moteur) if x) for mo in moteurs],
                "remarques": m.remarques or "",
                **_courroie(moteurs),
            })
        res.sort(key=lambda x: (x["energie"] or "", x["puissance_ch"] or 0, x["libelle"]))
        return {"source": "referentiel", "elements": res}
    _nom, cat = _catalogue_marque(nom_marque)
    versions = cat.get(cle) or []
    _base, generation = _decouper(cle or "")
    res = []
    for v in versions:
        if not isinstance(v, list) or not v:
            continue
        m = _PERIODE.match(str(v[3])) if len(v) > 3 and v[3] else None
        res.append({
            "id": None, "libelle": str(v[0]),
            "version": " – ".join(x for x in (generation.split(",")[0].strip() if generation else "", str(v[0])) if x),
            "puissance_ch": v[1] if len(v) > 1 else None, "energie": v[2] if len(v) > 2 else None,
            "annee_debut": int(m.group(1)) if m else None,
            "annee_fin": int(m.group(2)) if m and m.group(2) else None,
            "mois_debut": None, "mois_fin": None, "portes": None, "places": None, "reservoir": None,
            "batterie": None, "moteurs": [], "remarques": "",
        })
    return {"source": "catalogue", "elements": res}
