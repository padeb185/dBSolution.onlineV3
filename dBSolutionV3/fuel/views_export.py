"""
Export CSV des pleins de carburant, des recharges électriques et des pleins d'AdBlue.

Un véhicule (?vehicule=<id>) ou tous les véhicules de la société ; période : mois, trimestre, année ou tout
(?periode=mois|trimestre|annee|all&annee=&mois=&trimestre=).

Chaque ligne est un plein. La consommation et le coût au kilomètre suivent core.plein_a_plein : l'énergie d'un plein
est consommée jusqu'au plein suivant, le dernier plein n'est donc pas compté ; la ligne d'un plein porte le tronçon
qu'il clôture (kilomètres depuis le plein précédent, quantité consommée sur ce tronçon).
Séparateur point-virgule, virgule décimale, BOM pour Excel.
"""
import csv
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils import timezone
from django.utils.translation import gettext as _

from adblue.models import AdBlue
from core.plein_a_plein import ZERO, bilan, restant_avant, troncons
from recharge.models import Electricite
from . import totaux_energie as te
from .models import Fuel

FAMILLES = {
    "carburant": {"modele": Fuel, "km": "kilometrage_fuel", "quantite": "litres", "prix": "prix_refuelling",
                  "prix_unitaire": "prix_litre", "complet": "plein_complet", "unite": "L", "fichier": "carburant"},
    "electricite": {"modele": Electricite, "km": "kilometrage_electricite", "quantite": "kW",
                    "prix": "prix_recharge", "prix_unitaire": "prix_watt", "complet": "recharge_complete",
                    "unite": "kWh", "fichier": "recharges"},
    "adblue": {"modele": AdBlue, "km": "kilometrage_adblue", "quantite": "litres", "prix": "prix_adblue",
               "prix_unitaire": "prix_litre", "complet": None, "unite": "L", "fichier": "adblue"},
}


def _jour(d):
    if d is None:
        return None
    if hasattr(d, "hour"):
        return timezone.localtime(d).date() if timezone.is_aware(d) else d.date()
    return d


def _bornes(request):
    """(début, fin, libellé de fichier) ; (None, None, « tout ») pour toute la période."""
    if request.GET.get("periode") == "all":
        return None, None, "tout"
    periode = te.Periode.depuis_requete(request)
    return periode.debut, periode.fin, periode.slug


def _capacite(famille, obj):
    if famille == "carburant":
        return Fuel.capacite_reservoir(obj.voiture_exemplaire)
    if famille == "electricite":
        return obj.capacite_batterie_kwh
    return None


def _nombre(x, decimales=2):
    if x is None or x == "":
        return ""
    return f"{Decimal(str(x)):.{decimales}f}".replace(".", ",")


def lignes_export(famille, societe, vehicule_id=None, debut=None, fin=None):
    """
    → (lignes, totaux). Les tronçons sont calculés sur tout l'historique de chaque véhicule (un plein de la période
    peut clôturer un tronçon commencé avant), puis seules les lignes de la période sont gardées.
    """
    conf = FAMILLES[famille]
    modele = conf["modele"]
    qs = modele.objects.filter(societe=societe).exclude(voiture_exemplaire_id__isnull=True)
    if vehicule_id:
        qs = qs.filter(voiture_exemplaire_id=vehicule_id)
    qs = qs.select_related("voiture_exemplaire__voiture_modele__voiture_marque").order_by(
        "voiture_exemplaire_id", "date", conf["km"])

    par_vehicule = {}
    for obj in qs:
        par_vehicule.setdefault(obj.voiture_exemplaire_id, []).append(obj)

    lignes, troncons_periode = [], []
    totaux = {"nb": 0, "quantite": ZERO, "ttc": ZERO, "ht": ZERO, "tva": ZERO}
    for objets in par_vehicule.values():
        ids = [o.pk for o in objets]
        liste, _methode = troncons(modele.releves_consommation(modele.objects.filter(pk__in=ids)))
        par_ref = {t["ref"]: t for t in liste}
        dernier = objets[-1].pk if len(objets) > 1 else None
        for obj in objets:
            jour = _jour(getattr(obj, "date_recharge", None) or obj.date)
            if (debut and (jour is None or jour < debut)) or (fin and (jour is None or jour > fin)):
                continue
            quantite = Decimal(str(getattr(obj, conf["quantite"]) or 0))
            complet = bool(getattr(obj, conf["complet"])) if conf["complet"] else None
            niveau = getattr(obj, "niveau_restant", "") or ""
            capacite = _capacite(famille, obj)
            restant = restant_avant(quantite, bool(complet), niveau, capacite)
            t = par_ref.get(obj.pk)
            if t:
                troncons_periode.append(t)
            nom, immat = te._vehicule(obj)
            ttc = Decimal(str(getattr(obj, conf["prix"]) or 0))
            ht = Decimal(str(obj.montant_ht or 0))
            tva = Decimal(str(obj.montant_tva or 0))
            lignes.append({
                "date": jour, "vehicule": nom, "immat": immat,
                "type": obj.get_type_carburant_display() if famille == "carburant" else (
                    obj.get_conditionnement_display() if famille == "adblue" else ""),
                "station": obj.nom_station or "", "pays": obj.pays or "",
                "km": getattr(obj, conf["km"]), "quantite": quantite, "complet": complet,
                "niveau": obj.get_niveau_restant_display() if niveau else "",
                "capacite": capacite, "restant": restant,
                "prix_unitaire": getattr(obj, conf["prix_unitaire"]), "ttc": ttc, "ht": ht, "tva": tva,
                "km_troncon": t["km"] if t else None, "quantite_troncon": t["quantite"] if t else None,
                "cout_troncon": t["cout"] if t else None,
                "conso": t["quantite"] * 100 / t["km"] if t else None,
                "cout_km": t["cout"] / t["km"] if t else None,
                "dernier": obj.pk == dernier,
            })
            totaux["nb"] += 1
            totaux["quantite"] += quantite
            totaux["ttc"] += ttc
            totaux["ht"] += ht
            totaux["tva"] += tva
    lignes.sort(key=lambda l: (l["vehicule"], l["immat"], l["date"] or timezone.localdate(), l["km"] or 0))
    totaux["troncons"] = bilan(troncons_periode)
    return lignes, totaux


def _export(request, famille):
    conf = FAMILLES[famille]
    unite = conf["unite"]
    debut, fin, slug = _bornes(request)
    vehicule_id = request.GET.get("vehicule") or None
    lignes, totaux = lignes_export(famille, request.user.societe, vehicule_id, debut, fin)

    cible = "tous_vehicules"
    if vehicule_id:
        cible = (lignes[0]["immat"] if lignes else "vehicule").replace(" ", "").replace("/", "-") or "vehicule"
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{conf["fichier"]}_{cible}_{slug}.csv"'
    response.write("\ufeff")  # BOM pour Excel

    w = csv.writer(response, delimiter=";")
    entete = [_("Date"), _("Véhicule"), _("Immatriculation")]
    if famille != "electricite":
        entete.append(_("Type"))
    entete += [_("Station"), _("Pays"), _("Kilométrage"), f'{_("Quantité")} ({unite})']
    if conf["complet"]:
        entete += [_("Plein complet"), _("Niveau restant saisi"), f'{_("Capacité")} ({unite})',
                   f'{_("Restant avant le plein")} ({unite})']
    entete += [f'{_("Prix unitaire")} (€/{unite})', _("Montant TTC (€)"), _("Montant HT (€)"), _("TVA (€)"),
               _("Km depuis le plein précédent"), f'{_("Quantité consommée sur ce tronçon")} ({unite})',
               _("Coût du tronçon (€)"), f'{_("Consommation")} ({unite}/100 km)', _("Coût au km (€)"),
               _("Dernier plein (non compté)")]
    w.writerow(entete)

    def ligne_csv(l):
        r = [l["date"].strftime("%d/%m/%Y") if l["date"] else "", l["vehicule"], l["immat"]]
        if famille != "electricite":
            r.append(l["type"])
        r += [l["station"], l["pays"], l["km"] if l["km"] is not None else "", _nombre(l["quantite"])]
        if conf["complet"]:
            r += [_("oui") if l["complet"] else _("non"), l["niveau"], _nombre(l["capacite"]), _nombre(l["restant"])]
        r += [_nombre(l["prix_unitaire"], 4 if famille == "electricite" else 3), _nombre(l["ttc"]), _nombre(l["ht"]),
              _nombre(l["tva"]), _nombre(l["km_troncon"], 0), _nombre(l["quantite_troncon"]),
              _nombre(l["cout_troncon"]), _nombre(l["conso"]), _nombre(l["cout_km"], 3),
              _("oui") if l["dernier"] else ""]
        return r

    for l in lignes:
        w.writerow(ligne_csv(l))

    # Ligne de total : quantités et montants de tous les pleins de la période ; consommation et coût au km
    # sur les tronçons clôturés dans la période (dernier plein non compté)
    total = [_("TOTAL"), f'{totaux["nb"]}', ""]
    if famille != "electricite":
        total.append("")
    total += ["", "", "", _nombre(totaux["quantite"])]
    if conf["complet"]:
        total += ["", "", "", ""]
    tr = totaux["troncons"]
    total += ["", _nombre(totaux["ttc"]), _nombre(totaux["ht"]), _nombre(totaux["tva"]),
              _nombre(tr["km"], 0), _nombre(tr["quantite"]), _nombre(tr["cout"]),
              _nombre(tr["conso"]) if tr["km"] > 0 else "", _nombre(tr["cout_km"], 3) if tr["km"] > 0 else "", ""]
    w.writerow(total)
    return response


@login_required
def export_carburant_csv(request):
    return _export(request, "carburant")


@login_required
def export_recharge_csv(request):
    return _export(request, "electricite")


@login_required
def export_adblue_csv(request):
    return _export(request, "adblue")
