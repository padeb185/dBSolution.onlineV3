"""
Catalogue en cascade des formulaires de liaison (moteur, boîte, embrayage, freins, pneus).

Au lieu d'une liste déroulante avec tout le catalogue, on choisit niveau par niveau
(ex. moteur : fabricant → cylindrée → puissance) ; les composants compatibles avec le modèle
du véhicule restent proposés en premier, au-dessus de la recherche.
"""
from django.utils.translation import gettext_lazy as _

VIDE = "__vide__"          # valeur d'un niveau non renseigné (None / "")
MAX_RESULTATS = 40         # au-delà, on demande de préciser avant d'afficher les composants


def _nombre(v):
    return f"{v:g}" if isinstance(v, float) else str(v)


def _moteur(m):
    morceaux = [m.motoriste, f"{m.cylindree_l:g} L" if m.cylindree_l else "", m.code_moteur,
                m.get_carburant_display(), _("%(ch)s ch") % {"ch": m.puissance_ch} if m.puissance_ch else ""]
    return " ".join(str(x) for x in morceaux if x)


def _boite(b):
    return " ".join(str(x) for x in (b.fabricant, b.get_type_de_boite_display(), b.nom_du_type) if x)


def _embrayage(e):
    texte = " ".join(str(x) for x in (e.get_fabricant_display(), e.get_type_embrayage_display(), e.nom_du_type) if x)
    return f"{texte} – {e.diametre_affichage}"


def _frein(f):
    return f.libelle


def _pneu(p):
    morceaux = [p.get_manufacturier_display(), p.get_type_pneus_display(), p.nom_type or "", p.taille,
                f"{p.indice_charge or ''}{p.indice_vitesse or ''}"]
    if p.emplacement == "avant_arriere":
        morceaux.append(str(_("(Av. et Ar.)")))
    if p.numero_oem and p.numero_oem.lower() != "none":
        morceaux.append(p.numero_oem)
    return " ".join(str(x) for x in morceaux if x)


def _resume_modeles(obj):
    """Modèles équipés (référentiel) : « Toyota Camry XV70, Lexus ES… »."""
    r = getattr(obj, "resume_modeles", None)
    if callable(r):
        r = r()
    if r:
        return r
    rel = getattr(obj, "voitures_modeles", None)
    if rel is None:
        return ""
    modeles = list(rel.select_related("voiture_marque")[:4])
    txt = ", ".join(f"{m.voiture_marque} {m}" for m in modeles[:3])
    return txt + ("…" if len(modeles) > 3 else "")


def configuration(type_composant):
    """Modèle, relation véhicule, niveaux (champ, libellé) et libellé d'un composant."""
    from ..voiture_moteur.models import MoteurVoiture
    from ..voiture_boite.models import VoitureBoite
    from ..voiture_embrayage.models import VoitureEmbrayage
    from ..voiture_freins_av.models import VoitureFreinsAV
    from ..voiture_freins_ar.models import VoitureFreinsAR
    from ..voiture_pneus.models import VoiturePneus
    from ..voiture_freins_tambours.models import VoitureFreinsTambour

    pneus = dict(modele=VoiturePneus, relation=None, libelle=_pneu,
                 niveaux=[("pneus_largeur", _("Largeur")), ("pneus_hauteur", _("Hauteur")),
                          ("pneus_jante", _("Jante")), ("manufacturier", _("Manufacturier"))],
                 ordre=("manufacturier", "nom_type", "pneus_largeur", "pneus_hauteur", "pneus_jante"))
    configs = {
        "moteur": dict(modele=MoteurVoiture, relation="moteurs", libelle=_moteur,
                       niveaux=[("motoriste", _("Fabricant")), ("cylindree_l", _("Cylindrée (L)")),
                                ("puissance_ch", _("Puissance (ch)"))],
                       ordre=("motoriste", "cylindree_l", "puissance_ch", "code_moteur")),
        "boite": dict(modele=VoitureBoite, relation="boites", libelle=_boite,
                      niveaux=[("fabricant", _("Fabricant")), ("type_de_boite", _("Type de boîte")),
                               ("nom_du_type", _("Désignation"))],
                      ordre=("fabricant", "type_de_boite", "nom_du_type")),
        "embrayage": dict(modele=VoitureEmbrayage, relation="embrayages", libelle=_embrayage,
                          niveaux=[("fabricant", _("Fabricant")), ("type_embrayage", _("Type d'embrayage")),
                                   ("volant_moteur", _("Volant moteur")), ("diametre_mm", _("Diamètre du disque (mm)"))],
                          ordre=("fabricant", "type_embrayage", "nom_du_type")),
        "frein": dict(modele=VoitureFreinsAV, relation="freins_av", libelle=_frein,
                      niveaux=[("type_frein", _("Type de frein")), ("taille_disque_av", _("Diamètre du disque (mm)")),
                               ("marque_etrier", _("Marque de l'étrier"))],
                      ordre=("designation", "taille_disque_av")),
        "frein_ar": dict(modele=VoitureFreinsAR, relation="freins_ar", libelle=_frein,
                         niveaux=[("type_frein", _("Type de frein")), ("taille_disque_ar", _("Diamètre du disque (mm)")),
                                  ("marque_etrier", _("Marque de l'étrier"))],
                         ordre=("designation", "taille_disque_ar")),
        "tambour_av": dict(modele=VoitureFreinsTambour, relation="freins_tambours", libelle=_frein,
                           filtre={"essieu": "AV"},
                           niveaux=[("diametre_tambour", _("Diamètre du tambour (mm)")),
                                    ("marque_tambour", _("Marque du tambour"))],
                           ordre=("designation", "diametre_tambour")),
        "tambour_ar": dict(modele=VoitureFreinsTambour, relation="freins_tambours", libelle=_frein,
                           filtre={"essieu": "AR"},
                           niveaux=[("diametre_tambour", _("Diamètre du tambour (mm)")),
                                    ("marque_tambour", _("Marque du tambour"))],
                           ordre=("designation", "diametre_tambour")),
        "pneus_avant": pneus,
        "pneus_arriere": pneus,
    }
    return configs.get(type_composant)


def queryset_base(request, exemplaire, type_composant, cfg, tout=False):
    """Catalogue cherchable : sans les composants déjà liés (pneus : ceux de la société pour cet essieu)."""
    if type_composant.startswith("pneus_"):
        from .views import _pneus_compatibles
        return _pneus_compatibles(request, type_composant.split("_", 1)[1])
    deja = getattr(exemplaire, cfg["relation"]).values_list("pk", flat=True)
    qs = cfg["modele"].objects.exclude(pk__in=list(deja)).filter(**cfg.get("filtre", {}))
    if not tout:
        qs, _libelle = filtre_vehicule(exemplaire, type_composant, qs)
    return qs


def filtre_vehicule(exemplaire, type_composant, qs):
    """
    Restreint la recherche au véhicule : moteur → constructeur et modèle ; boîte → constructeur, modèle et moteur ;
    embrayage → constructeur, modèle, moteur et boîte. Un critère qui ne donne aucun résultat est abandonné
    (du plus précis au plus large). Retourne (queryset, [critères appliqués]).
    """
    modele = exemplaire.voiture_modele
    if type_composant in ("frein", "frein_ar", "tambour_av", "tambour_ar"):
        # Freins : systèmes du constructeur du véhicule (fabricants de la fiche ou modèles équipés) ;
        # aucun système pour ce constructeur → tout le catalogue
        from voiture.voiture_freins_av.fabricants import filtrer_par_fabricant
        marque_id = getattr(exemplaire, "voiture_marque_id", None) or (modele.voiture_marque_id if modele else None)
        if marque_id:
            filtre = filtrer_par_fabricant(qs, marque_id)
            if filtre.exists():
                marque = getattr(exemplaire, "voiture_marque", None) or (modele.voiture_marque if modele else "")
                return filtre, [str(marque)]
        return qs, []
    if type_composant not in ("moteur", "boite", "embrayage") or modele is None:
        return qs, []
    from django.db.models import Q
    marque_id, nom = modele.voiture_marque_id, (modele.nom_modele or "").strip()
    base = {"voitures_modeles__voiture_marque_id": marque_id, "voitures_modeles__nom_modele__iexact": nom}
    criteres = [str(modele.voiture_marque), nom]
    moteurs = list(exemplaire.moteurs.all()) if type_composant in ("boite", "embrayage") else []
    boites = list(exemplaire.boites.all()) if type_composant == "embrayage" else []

    essais = []
    if type_composant == "moteur":
        essais.append((Q(**base), criteres))
    elif type_composant == "boite":
        if moteurs:
            q = Q(**base, voitures_modeles__moteurs__in=moteurs) | Q(pk__in=[m.boite_id for m in moteurs if m.boite_id])
            essais.append((q, criteres + [", ".join(m.code_moteur or str(m) for m in moteurs)]))
        essais.append((Q(**base), criteres))
    else:
        libelle_m = ", ".join(m.code_moteur or str(m) for m in moteurs)
        libelle_b = ", ".join(" ".join(x for x in (b.fabricant, b.nom_du_type) if x) or str(b) for b in boites)
        if moteurs and boites:
            essais.append((Q(**base, voitures_modeles__moteurs__in=moteurs) & Q(boites__in=boites),
                           criteres + [libelle_m, libelle_b]))
        if boites:
            essais.append((Q(**base) & Q(boites__in=boites), criteres + [libelle_b]))
            essais.append((Q(boites__in=boites), [libelle_b]))
        if moteurs:
            essais.append((Q(**base, voitures_modeles__moteurs__in=moteurs), criteres + [libelle_m]))
        essais.append((Q(**base), criteres))
    for q, libelle in essais:
        filtre = qs.filter(q).distinct()
        if filtre.exists():
            return qs.filter(pk__in=filtre.values("pk")), [x for x in libelle if x]
    return qs.none(), criteres


def _libelle_valeur(modele, champ, valeur):
    if valeur in (None, ""):
        return str(_("Non renseigné"))
    field = modele._meta.get_field(champ)
    if field.choices:
        return str(dict(field.flatchoices).get(valeur, valeur))
    return _nombre(valeur)


def _filtrer(qs, champ, valeur):
    if valeur == VIDE:
        from django.db.models import Q
        f = qs.model._meta.get_field(champ)
        cond = Q(**{f"{champ}__isnull": True})
        if f.get_internal_type() in ("CharField", "TextField"):
            cond |= Q(**{champ: ""})
        return qs.filter(cond)
    return qs.filter(**{champ: valeur})


def cascade(qs, cfg, valeurs):
    """
    valeurs : choix déjà faits pour les premiers niveaux. Retourne un dict :
    niveau suivant (index, libellé, options avec nombre de composants) et composants
    quand la sélection est assez précise (ou tous les niveaux choisis).
    """
    niveaux = cfg["niveaux"]
    for (champ, _l), v in zip(niveaux, valeurs):
        qs = _filtrer(qs, champ, v)
    k = min(len(valeurs), len(niveaux))
    total = qs.count()
    res = {"niveau": k, "total": total, "options": [], "items": None}
    if k < len(niveaux):
        champ, libelle = niveaux[k]
        res["libelle"] = str(libelle)
        compte = {}
        for v in qs.values_list(champ, flat=True):
            cle = VIDE if v in (None, "") else v
            compte[cle] = compte.get(cle, 0) + 1
        def tri(item):
            v = item[0]
            return (v == VIDE, 0 if isinstance(v, (int, float)) else 1,
                    v if isinstance(v, (int, float)) else str(_libelle_valeur(qs.model, champ, v)).lower())
        res["options"] = [{"v": _nombre(v) if v != VIDE else VIDE,
                           "l": _libelle_valeur(qs.model, champ, None if v == VIDE else v), "n": n}
                          for v, n in sorted(compte.items(), key=tri)]
    if k >= len(niveaux) or total <= MAX_RESULTATS:
        res["items"] = [{"id": str(o.pk), "l": cfg["libelle"](o), "m": _resume_modeles(o)}
                        for o in qs.order_by(*cfg["ordre"])[:200]]
    return res
