"""
Historique et statistiques des remplacements de disques et de plaquettes de frein d'un véhicule.

Aucune donnée supplémentaire n'est enregistrée : chaque remplacement est déjà mémorisé dans l'intervention
qui l'a fait, avec son kilométrage — un élément dont l'état est « Remplacé » dans :
- un contrôle des freins (ControleFreins, kilométrage du contrôle) ;
- un checkup (Checkup, kilométrage du checkup) ;
- un checkup piste (CheckupTrack, kilométrage du checkup piste).
Les statistiques (nombre, kilométrage du dernier remplacement, kilomètres parcourus depuis, intervalle
moyen / minimum / maximum entre deux remplacements, prochain remplacement estimé) sont recalculées à
chaque affichage.
"""
from django.utils.translation import gettext_lazy as _

REMPLACE = "REMPLACE"

ELEMENTS = [
    ("disques_av", _("Disques avant")),
    ("plaquettes_av", _("Plaquettes avant")),
    ("disques_ar", _("Disques arrière")),
    ("plaquettes_ar", _("Plaquettes arrière")),
]


def _sources():
    from maintenance.check_up.models import Checkup
    from maintenance.checkup_track.models import CheckupTrack
    from maintenance.freins.models import ControleFreins
    return [
        (ControleFreins, _("Contrôle des freins"), "kilometrage_controle_brake", "freins:freins_detail", {
            "disques_av": "avant_freins_d_disques_remplacer",
            "plaquettes_av": "avant_freins_pl_plaquettes_remplacer",
            "disques_ar": "arriere_freins_d_disques_remplacer",
            "plaquettes_ar": "arriere_freins_pl_plaquettes_remplacer",
        }),
        (Checkup, _("Checkup"), "kilometrage_checkup", None, {
            "disques_av": "freins_disques_av_remplacer",
            "plaquettes_av": "freins_plaquettes_av_remplacer",
            "disques_ar": "freins_disques_ar_remplacer",
            "plaquettes_ar": "freins_plaquettes_ar_remplacer",
        }),
        (CheckupTrack, _("Checkup piste"), "kilometrage_checkup_track", None, {
            "disques_av": "freins_epaisseur_disques_av_etat",
            "plaquettes_av": "freins_plaquettes_remplacer_av_etat",
            "disques_ar": "freins_epaisseur_disques_ar_etat",
            "plaquettes_ar": "freins_plaquettes_remplacer_ar_etat",
        }),
    ]


def historique_remplacements(exemplaire):
    """Interventions où au moins un disque ou une plaquette a été remplacé, triées par kilométrage."""
    from django.db.models import Q
    from django.urls import reverse
    lignes = []
    for modele, libelle, champ_km, url_detail, champs in _sources():
        filtre = Q()
        for champ in champs.values():
            filtre |= Q(**{champ: REMPLACE})
        for obj in modele.objects.filter(filtre, voiture_exemplaire=exemplaire):
            remplaces = [cle for cle, champ in champs.items() if getattr(obj, champ, None) == REMPLACE]
            lignes.append({
                "source": libelle,
                "km": getattr(obj, champ_km, None),
                "date": getattr(obj, "date", None) or getattr(obj, "created_at", None),
                "elements": remplaces,
                "libelles": [lib for cle, lib in ELEMENTS if cle in remplaces],
                "disques": any(c.startswith("disques") for c in remplaces),
                "plaquettes": any(c.startswith("plaquettes") for c in remplaces),
                "url": reverse(url_detail, args=[obj.pk]) if url_detail else "",
            })
    lignes.sort(key=lambda l: (l["km"] is None, l["km"] or 0, str(l["date"] or "")))
    return lignes


def _stats(kms, km_actuel):
    kms = sorted(k for k in kms if k is not None)
    intervalles = [b - a for a, b in zip(kms, kms[1:])]
    dernier = kms[-1] if kms else None
    moyenne = round(sum(intervalles) / len(intervalles)) if intervalles else None
    depuis = (km_actuel - dernier) if (dernier is not None and km_actuel >= dernier) else None
    return {
        "nombre": len(kms),
        "premier_km": kms[0] if kms else None,
        "dernier_km": dernier,
        "km_depuis": depuis,
        "intervalle_moyen": moyenne,
        "intervalle_min": min(intervalles) if intervalles else None,
        "intervalle_max": max(intervalles) if intervalles else None,
        # Estimation du prochain remplacement d'après l'intervalle moyen observé
        "prochain_km": (dernier + moyenne) if (dernier is not None and moyenne) else None,
    }


def statistiques_freins(exemplaire):
    historique = historique_remplacements(exemplaire)
    km_actuel = getattr(exemplaire, "kilometres_chassis", None) or 0
    elements = []
    for cle, libelle in ELEMENTS:
        s = _stats([l["km"] for l in historique if cle in l["elements"]], km_actuel)
        s.update(cle=cle, libelle=libelle)
        elements.append(s)
    return {
        "historique": historique,
        "elements": elements,
        "km_actuel": km_actuel,
        "nb_interventions": len(historique),
        "nb_disques_et_plaquettes": sum(1 for l in historique if l["disques"] and l["plaquettes"]),
        "nb_disques_seuls": sum(1 for l in historique if l["disques"] and not l["plaquettes"]),
        "nb_plaquettes_seules": sum(1 for l in historique if l["plaquettes"] and not l["disques"]),
    }
