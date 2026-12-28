"""
Compatibilités du référentiel pour lier les composants d'un véhicule :
marque › modèle (variante) › moteur → boîtes possibles avec ce moteur → embrayages possibles avec cette boîte et ce moteur.

Le référentiel relie moteurs, boîtes et embrayages aux variantes (VoitureModele) et les embrayages aux boîtes.
« Boîtes possibles avec ce moteur » : boîtes des variantes de la même génération / phase qui n'ont que ce
moteur (lien précis), plus la boîte indiquée sur la fiche du moteur ; sans information précise, toutes les
boîtes de la variante restent proposées. Même principe pour les embrayages, limités en plus à la boîte.
"""
from django.utils.translation import gettext as _

from ..voiture_boite.choix import _cle_generation, boites_compatibles, dedoublonner, est_manuelle


def _famille(modele):
    """Variantes de la même génération / phase (même marque et nom de modèle), liens préchargés."""
    from ..voiture_modele.models import VoitureModele
    freres = (VoitureModele.objects
              .filter(voiture_marque_id=modele.voiture_marque_id, nom_modele__iexact=(modele.nom_modele or "").strip())
              .prefetch_related("moteurs", "boites", "embrayages"))
    cle = _cle_generation(modele)
    return [m for m in freres if _cle_generation(m) == cle]


def _modele_entier(modele):
    """Toutes les variantes du modèle (même marque et nom), toutes générations : repli quand la variante
    et sa génération n'ont aucun lien (fiches génériques sans génération, ex. « Peugeot 208 Active »)."""
    from ..voiture_modele.models import VoitureModele
    return list(VoitureModele.objects
                .filter(voiture_marque_id=modele.voiture_marque_id, nom_modele__iexact=(modele.nom_modele or "").strip())
                .prefetch_related("moteurs", "boites", "embrayages"))


def _liens_pour(modele, famille=None):
    """Liens précis de la génération, complétés par ceux du modèle entier pour les moteurs absents."""
    liens = _liens_precis(famille if famille is not None else _famille(modele))
    for k, v in _liens_precis(_modele_entier(modele)).items():
        liens.setdefault(k, v)
    return liens


def _liens_precis(famille):
    """{moteur_id: (boîtes ids, embrayages ids)} d'après les variantes qui n'ont qu'un seul moteur."""
    liens = {}
    for m in famille:
        moteurs = list(m.moteurs.all())
        if len(moteurs) != 1:
            continue
        b, e = liens.setdefault(moteurs[0].pk, (set(), set()))
        b.update(x.pk for x in m.boites.all())
        e.update(x.pk for x in m.embrayages.all())
    return liens


def moteurs_compatibles(modele):
    """Moteurs de la variante (sinon de sa génération / phase)."""
    if not modele:
        return []
    moteurs = list(modele.moteurs.all())
    if not moteurs:
        vus = {}
        for m in _famille(modele):
            for mo in m.moteurs.all():
                vus[mo.pk] = mo
        if not vus:
            for m in _modele_entier(modele):
                for mo in m.moteurs.all():
                    vus[mo.pk] = mo
        moteurs = list(vus.values())
    return sorted(moteurs, key=lambda x: (x.carburant or "", x.cylindree_l or 0, x.puissance_ch or 0, x.code_moteur or ""))


def boites_pour(modele, moteurs=None):
    """Boîtes de la variante compatibles avec le(s) moteur(s) choisi(s) ou lié(s)."""
    alias = {}
    base = boites_compatibles(modele, alias)
    moteurs = [m for m in (moteurs or []) if m]
    if not modele or not moteurs or len(base) <= 1:
        return base
    liens = _liens_pour(modele)
    permises = set()
    for mo in moteurs:
        permises |= liens.get(mo.pk, (set(), set()))[0]
        if getattr(mo, "boite_id", None):
            permises.add(mo.boite_id)
    # Lien vers un doublon : vaut pour la boîte gardée
    permises = {alias.get(p, p) for p in permises}
    filtrees = [b for b in base if b.pk in permises]
    return filtrees or base


def embrayages_pour(modele, boites=None, moteurs=None):
    """
    Embrayages compatibles avec la boîte (et le moteur) : ceux de la variante reliés à la boîte, sinon ceux
    de la boîte ; aucun pour une boîte automatique sans embrayage (convertisseur, double embrayage intégré…).
    """
    from ..voiture_embrayage.models import VoitureEmbrayage
    boites = [b for b in (boites or []) if b]
    if boites and modele:
        # Boîte gardée parmi des doublons : les embrayages de ses doublons comptent aussi
        alias = {}
        boites_compatibles(modele, alias)
        gardees = {b.pk for b in boites}
        from ..voiture_boite.models import VoitureBoite
        en_plus = [pk for pk, garde in alias.items() if garde in gardees and pk not in gardees]
        if en_plus:
            boites = boites + list(VoitureBoite.objects.filter(pk__in=en_plus))
    moteurs = [m for m in (moteurs or []) if m]
    base = list(VoitureEmbrayage.objects.filter(voitures_modeles=modele).distinct()) if modele else []
    famille = None
    if modele and not base:
        famille = _famille(modele)
        vus = {}
        for m in famille:
            for e in m.embrayages.all():
                vus[e.pk] = e
        if not vus:
            for m in _modele_entier(modele):
                for e in m.embrayages.all():
                    vus[e.pk] = e
        base = list(vus.values())
    if boites:
        des_boites = list(VoitureEmbrayage.objects.filter(boites__in=boites).distinct())
        if not des_boites and all(not est_manuelle(b) for b in boites):
            return []
        ids = {e.pk for e in des_boites}
        candidats = [e for e in base if e.pk in ids] or des_boites or base
    else:
        candidats = base
    if moteurs and len(candidats) > 1 and modele:
        liens = _liens_pour(modele, famille)
        permis = set()
        for mo in moteurs:
            permis |= liens.get(mo.pk, (set(), set()))[1]
        candidats = [e for e in candidats if e.pk in permis] or candidats
    candidats = dedoublonner(candidats, libelle_embrayage)
    return sorted(candidats, key=lambda e: (e.fabricant or "", e.type_embrayage or "", e.nom_du_type or ""))


def embrayages_choix(modele):
    """Tous les embrayages proposables pour la variante (les siens et ceux de ses boîtes) : choix valides du formulaire."""
    from ..voiture_embrayage.models import VoitureEmbrayage
    if not modele:
        return []
    vus = {e.pk: e for e in embrayages_pour(modele)}
    for e in VoitureEmbrayage.objects.filter(boites__in=boites_compatibles(modele, doublons=True)).distinct():
        vus.setdefault(e.pk, e)
    # Même embrayage encodé plusieurs fois (même libellé, même diamètre) : proposé une seule fois
    return sorted(dedoublonner(list(vus.values()), libelle_embrayage),
                  key=lambda e: (e.fabricant or "", e.type_embrayage or "", e.nom_du_type or ""))


def libelle_moteur(m):
    return " ".join(str(x) for x in (m.motoriste, f"{m.cylindree_l:g} L" if m.cylindree_l else "", m.code_moteur,
                                      m.get_carburant_display() if m.carburant else "",
                                      _("%(ch)s ch") % {"ch": m.puissance_ch} if m.puissance_ch else "") if x)


def libelle_embrayage(e):
    texte = " ".join(str(x) for x in (e.get_fabricant_display() if e.fabricant else "",
                                       e.get_type_embrayage_display() if e.type_embrayage else "",
                                       e.nom_du_type) if x) or str(e)
    # Diamètre toujours indiqué : plusieurs embrayages peuvent porter le même nom
    return f"{texte} – {e.diametre_affichage}"


def compatibilites_json(modeles, boites_par_variante=None):
    """
    Pour le formulaire de création (référentiel d'une marque, liens préchargés) :
    {variante_id: {"moteurs": [...], "liens_boites": {moteur_id: [boîtes ids]}, "embrayages": [...]}}.
    Les embrayages portent les boîtes et moteurs avec lesquels ils fonctionnent (listes vides = pas de restriction).
    """
    familles, entiers = {}, {}
    for m in modeles:
        entiers.setdefault((m.voiture_marque_id, (m.nom_modele or "").strip().casefold()), []).append(m)
        familles.setdefault((m.voiture_marque_id, (m.nom_modele or "").strip().casefold(),
                             _cle_generation(m)[1:]), []).append(m)
    resultat = {}
    for famille in familles.values():
        entier = entiers[(famille[0].voiture_marque_id, (famille[0].nom_modele or "").strip().casefold())]
        liens = _liens_precis(famille)
        for k, v in _liens_precis(entier).items():
            liens.setdefault(k, v)
        moteurs_famille = ({mo.pk: mo for m in famille for mo in m.moteurs.all()}
                           or {mo.pk: mo for m in entier for mo in m.moteurs.all()})
        emb_famille = ({e.pk: e for m in famille for e in m.embrayages.all()}
                       or {e.pk: e for m in entier for e in m.embrayages.all()})
        for m in famille:
            moteurs = sorted(m.moteurs.all() or moteurs_famille.values(),
                             key=lambda x: (x.carburant or "", x.cylindree_l or 0, x.puissance_ch or 0))
            propres = list(m.embrayages.all()) or list(emb_famille.values())
            ids_variante = {e.pk for e in propres}
            embrayages = {e.pk: e for e in propres}
            for b in (boites_par_variante or {}).get(m.pk, []):
                for e in b.embrayages.all():
                    embrayages.setdefault(e.pk, e)
            embrayages = list(embrayages.values())
            resultat[m.pk] = {
                "moteurs": [{"id": str(mo.pk), "libelle": libelle_moteur(mo)} for mo in moteurs],
                "liens_boites": {str(mo.pk): sorted(str(b) for b in liens.get(mo.pk, (set(), set()))[0]
                                                    | ({mo.boite_id} if mo.boite_id else set()))
                                 for mo in moteurs},
                "embrayages": [{"id": str(e.pk), "libelle": libelle_embrayage(e), "variante": e.pk in ids_variante,
                                "boites": [str(b.pk) for b in e.boites.all()],
                                "moteurs": [str(k) for k, (_b, es) in liens.items() if e.pk in es]}
                               for e in embrayages],
            }
    return resultat
