"""
Amortissement d'un véhicule – données du graphique de la fiche « Finances ».

Deux cas :
  • véhicule comptabilisé (achat, crédit ou leasing financier lié à une immobilisation) :
    plan d'amortissement comptable de l'immobilisation (compta.Immobilisation) ;
  • sinon (véhicule privé, pas de financement encodé…) : amortissement économique linéaire
    du coût d'acquisition jusqu'à la valeur de revente estimée, sur la durée du financement
    ou la durée usuelle du pays (prorata au mois pour la première année).
Renting (leasing opérationnel) : le véhicule n'appartient pas à la société, pas d'amortissement.
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from django.utils.translation import gettext as _

D = Decimal
ZERO = D("0.00")
R2 = D("0.01")


def _r2(x):
    return D(x or 0).quantize(R2, rounding=ROUND_HALF_UP)


def _financement(ex):
    try:
        return ex.financement
    except Exception:
        return None


def _vente(ex):
    try:
        return ex.ventes.filter(statut="EMISE").order_by("-date_vente").first()
    except Exception:
        return None


def _plan_economique(depart, residuel, debut, duree):
    """Plan linéaire par année civile : [{annee, dotation, cumul, vnc}]."""
    base = max(depart - residuel, ZERO)
    if not base or not duree:
        return []
    annuel = base / duree
    fraction = D(13 - debut.month) / 12
    plan, cumul, annee = [], ZERO, debut.year
    for i in range(duree + 2):
        dotation = annuel * (fraction if i == 0 else 1)
        dotation = _r2(min(dotation, base - cumul))
        if dotation <= 0:
            break
        cumul += dotation
        plan.append({"annee": annee, "dotation": dotation, "cumul": cumul, "vnc": _r2(depart - cumul)})
        annee += 1
    return plan


def _vnc_a(depart, debut, plan, jour):
    """Valeur nette à une date donnée (interpolation au mois dans l'année en cours)."""
    if jour < debut:
        return depart
    precedente = depart
    for p in plan:
        if p["annee"] < jour.year:
            precedente = p["vnc"]
            continue
        if p["annee"] == jour.year:
            mois_annee = 13 - debut.month if p["annee"] == debut.year else 12
            ecoules = jour.month - (debut.month - 1 if p["annee"] == debut.year else 0)
            part = D(max(min(ecoules, mois_annee), 0)) / D(mois_annee or 1)
            return _r2(precedente - p["dotation"] * part)
        break
    return precedente


def amortissement_vehicule(ex, aujourdhui=None):
    """
    Données d'amortissement du véhicule, ou {"indisponible": raison} quand il manque des informations.
    Clés : methode, libelle_methode, debut, duree, valeur_depart, valeur_residuelle, dotation_annuelle,
    plan, vnc_aujourdhui, vente, graphique (dict prêt pour json_script).
    """
    aujourdhui = aujourdhui or date.today()
    fv = _financement(ex)

    if fv is not None and fv.mode == fv.Mode.RENTING:
        return {"indisponible": _("Renting (leasing opérationnel) : le véhicule n'appartient pas à la société, "
                                  "il n'est pas amorti. Les loyers sont repris dans les coûts.")}

    immo = getattr(fv, "immobilisation", None) if fv is not None else None
    if immo is not None and immo.amortissable and immo.base_amortissable:
        methode = "comptable"
        libelle = _("Plan d'amortissement comptable (immobilisation)")
        debut = immo.debut
        duree = int(immo.duree_annees or 0)
        depart = _r2(immo.valeur_comptable_brute)
        residuel = _r2(depart - immo.base_amortissable)
        plan = [{"annee": p["annee"], "dotation": _r2(p["dotation"]), "cumul": _r2(p["cumul"]),
                 "vnc": _r2(p["vnc"])} for p in immo.plan_amortissement()]
    else:
        methode = "economique"
        libelle = _("Amortissement économique linéaire (jusqu'à la valeur de revente estimée)")
        from core.pays import pays_societe
        from .financement import duree_amortissement_auto
        if fv is not None and fv.valeur_htva:
            ded = D(fv.tva_deductible_effective) / 100
            depart = _r2(D(fv.valeur_htva) * (1 + D(fv.taux_tva or 0) / 100 * (1 - ded)))
            debut = fv.date_debut or ex.date_achat
            duree = int(fv.duree_amortissement_annees or 0)
        else:
            depart = _r2(D(ex.prix_achat or 0) + D(ex.taxe_mise_en_circulation or 0) + D(ex.frais_achat or 0))
            debut = ex.date_achat
            duree = 0
        duree = duree or duree_amortissement_auto(pays_societe(ex.societe))
        if not depart:
            return {"indisponible": _("Encodez le prix d'achat (ou un financement) pour afficher l'amortissement.")}
        if not debut:
            return {"indisponible": _("Encodez la date d'achat pour afficher l'amortissement.")}
        residuel = min(_r2(ex.valeur_revente), depart)
        plan = _plan_economique(depart, residuel, debut, duree)

    if not plan:
        return {"indisponible": _("Rien à amortir : la valeur de revente couvre le coût d'acquisition.")}

    vente = _vente(ex)
    jour_ref = min(vente.date_vente, aujourdhui) if vente and vente.date_vente else aujourdhui
    vnc_jour = _vnc_a(depart, debut, plan, jour_ref)
    dotation_annuelle = _r2((depart - residuel) / duree) if duree else ZERO

    # Graphique : point de départ (achat) puis valeur nette au 31/12 de chaque année
    labels = [debut.strftime("%m/%Y")] + [str(p["annee"]) for p in plan]
    vnc = [float(depart)] + [float(p["vnc"]) for p in plan]
    dotations = [None] + [float(p["dotation"]) for p in plan]
    revente = [None] * len(labels)
    if vente and vente.date_vente:
        cle = str(vente.date_vente.year)
        if cle not in labels:
            labels.append(cle)
            vnc.append(None)
            dotations.append(None)
            revente.append(None)
        revente[labels.index(cle)] = float(_r2(vente.prix_htva))
    graphique = {
        "labels": labels,
        "vnc": vnc,
        "dotations": dotations,
        "residuel": [float(residuel)] * len(labels),
        "revente": revente,
        "textes": {
            "vnc": _("Valeur nette (€)"),
            "dotation": _("Amortissement de l'année (€)"),
            "residuel": _("Valeur résiduelle / revente estimée (€)") if methode == "economique"
                        else _("Valeur résiduelle (€)"),
            "revente": _("Prix de revente HTVA (€)"),
        },
    }
    return {
        "methode": methode,
        "libelle_methode": libelle,
        "debut": debut,
        "duree": duree,
        "valeur_depart": depart,
        "valeur_residuelle": residuel,
        "dotation_annuelle": dotation_annuelle,
        "plan": plan,
        "vnc_aujourdhui": vnc_jour,
        "date_reference": jour_ref,
        "vente": vente,
        "graphique": graphique,
    }
