"""
Rentabilité d'un véhicule (Données financières).

    coût d'acquisition  = prix d'achat + taxe de mise en circulation + autres frais d'achat
  + coûts d'utilisation = carburant + recharges + AdBlue (HTVA)
                        + carburant non encodé (estimation statique entre l'achat et la création du véhicule :
                          (km à la création − km d'achat) × consommation × prix approximatif)
                        + maintenances (internes au coût de revient – factures internes émises
                          et maintenances d'atelier non facturées – + garages externes HTVA)
                        + coûts annuels (assurance, taxe de circulation, vignettes, contrôle technique…)
  = coût total
  − valeur de revente (0 par défaut) ; véhicule vendu (facture de vente émise) : prix de vente HTVA,
    frais de vente HTVA ajoutés aux coûts, coûts annuels arrêtés à la date de vente, km arrêtés au km de vente
  = coût net
  − revenus des locations (HTVA)
  = résultat net du véhicule

Coût au kilomètre : coûts ÷ kilomètres parcourus depuis l'achat (km châssis − km de départ ; départ = km
d'achat, sinon premier kilométrage connu : voir kilometres_parcourus).
Les montants énergie sont HTVA : la TVA est récupérée par la société.
"""
from collections import OrderedDict
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from django.utils import timezone
from django.utils.translation import gettext_lazy as _

ZERO = Decimal("0.00")


def r2(x):
    return Decimal(x or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def date_depart(ex):
    """Début de la détention : date d'achat, sinon mise en circulation, sinon création de la fiche."""
    if ex.date_achat:
        return ex.date_achat
    if ex.date_mise_en_circulation:
        return ex.date_mise_en_circulation
    if ex.created_at:
        return timezone.localtime(ex.created_at).date() if timezone.is_aware(ex.created_at) else ex.created_at.date()
    return timezone.localdate()


def _jour(d):
    from datetime import datetime
    if isinstance(d, datetime):
        return timezone.localtime(d).date() if timezone.is_aware(d) else d.date()
    return d


# ------------------------------------------------------------------
# Énergie
# ------------------------------------------------------------------
def energie(ex):
    from adblue.models import AdBlue
    from fuel.models import Fuel
    from core.pays import pays_societe
    from fuel.totaux_energie import _ventiler
    from recharge.models import Electricite, RechargeCarburant

    res = OrderedDict([
        ("carburant", {"label": _("Carburant"), "quantite": ZERO, "unite": "L", "ht": ZERO, "ttc": ZERO, "nb": 0}),
        ("electricite", {"label": _("Recharges électriques"), "quantite": ZERO, "unite": "kWh", "ht": ZERO, "ttc": ZERO, "nb": 0}),
        ("adblue", {"label": _("AdBlue"), "quantite": ZERO, "unite": "L", "ht": ZERO, "ttc": ZERO, "nb": 0}),
    ])

    def ajouter(cle, obj, quantite, ttc, taux):
        ht, _tva = _ventiler(ttc, getattr(obj, "montant_ht", None), getattr(obj, "montant_tva", None), taux)
        l = res[cle]
        l["nb"] += 1
        l["quantite"] += Decimal(str(quantite or 0))
        l["ht"] += ht
        l["ttc"] += r2(ttc)

    for f in Fuel.objects.filter(voiture_exemplaire=ex):
        ajouter("carburant", f, f.litres, f.prix_refuelling, Fuel.TVA_CARBURANT.get(f.pays, 0))
    for e in Electricite.objects.filter(voiture_exemplaire=ex):
        ajouter("electricite", e, e.kW, e.prix_recharge, RechargeCarburant.TVA_ELECTRICITE.get(e.pays or pays_societe(getattr(ex, "societe", None)), 0))
    for a in AdBlue.objects.filter(voiture_exemplaire=ex):
        ajouter("adblue", a, a.litres, a.prix_adblue, AdBlue.TVA_CARBURANT.get(a.pays, 0))

    for l in res.values():
        l["ht"], l["ttc"] = r2(l["ht"]), r2(l["ttc"])
    return res


PRIX_CARBURANT_DEFAUT = Decimal("1.850")


def km_reference_carburant(ex):
    """
    Premier kilométrage introduit pour le véhicule (départ de l'estimation du carburant) :
    kilométrage à la création de la fiche ; pour une fiche plus ancienne (non mémorisé),
    premier kilométrage connu (pleins, maintenances, compteur actuel).
    Retourne (km, source) : source = "creation" ou "historique".
    """
    if ex.kilometrage_creation is not None:
        return int(ex.kilometrage_creation), "creation"
    from django.db.models import Min
    from fuel.models import Fuel
    from maintenance.models import Maintenance
    candidats = [int(ex.kilometres_chassis or 0)]
    m = Fuel.objects.filter(voiture_exemplaire=ex, kilometrage_fuel__gt=0).aggregate(m=Min("kilometrage_fuel"))["m"]
    if m:
        candidats.append(int(m))
    m = Maintenance.objects.filter(voiture_exemplaire=ex, kilometres_chassis__gt=0).aggregate(m=Min("kilometres_chassis"))["m"]
    if m:
        candidats.append(int(m))
    km = min(candidats)
    if ex.kilometrage_achat is not None:
        km = max(km, int(ex.kilometrage_achat))
    return km, "historique"


def prix_historique_vehicule(ex, pays):
    """
    Prix historique du carburant pour la période « achat → création de la fiche » du véhicule :
    moyenne des prix moyens mensuels à la pompe (constantes de core/prix_carburant_data) pour le pays
    de la société et le carburant du moteur.
    Retourne le dict de core.prix_carburant_historique.prix_moyen_periode complété de "disponible": True,
    ou {"disponible": False, "raison": ...} avec raison = "carburant" (électrique, gaz naturel, hydrogène,
    moteur inconnu), "pays" (hors Union européenne), "date_achat" (date d'achat non renseignée)
    ou "periode" (aucun relevé sur la période, dates incohérentes).
    """
    from core import prix_carburant_historique as historique

    moteur = getattr(ex, "voiture_moteur", None)
    serie = historique.serie_carburant(getattr(moteur, "carburant", "")) if moteur is not None else None
    if not serie:
        return {"disponible": False, "raison": "carburant"}
    if historique.code_pays(pays) not in historique.PRIX:
        return {"disponible": False, "raison": "pays"}
    debut = getattr(ex, "date_achat", None)
    if not debut:
        return {"disponible": False, "raison": "date_achat"}
    fin = getattr(ex, "created_at", None) or timezone.now()
    res = historique.prix_moyen_periode(pays, serie, debut, fin)
    if not res:
        return {"disponible": False, "raison": "periode"}
    res["disponible"] = True
    return res


def carburant_estime(ex, en, km=None):
    """
    Carburant non encodé (estimation statique) : période entre l'achat et la création du véhicule
    dans l'application, pendant laquelle aucun plein n'a été encodé.
        km = kilométrage à la création du véhicule − kilométrage d'achat
             (ex. créé à 192 000 km, acheté à 75 000 km → 117 000 km)
        litres = km × consommation moyenne ÷ 100 (moins les pleins éventuellement encodés sur cette période)
        coût TVAC = litres × prix approximatif ; HTVA = TVAC ÷ (1 + TVA carburant)
    Calcul figé : il ne dépend pas du kilométrage actuel.
    Consommation : saisie dans les données financières, sinon moyenne des pleins encodés.
    Prix : saisi, sinon moyenne des prix mensuels historiques du pays de la société et du carburant
    du véhicule entre la date d'achat et la création de la fiche (core/prix_carburant_historique),
    sinon prix moyen des pleins encodés, sinon 1,850 €/L.
    """
    from django.db.models import Sum
    from fuel.models import Fuel
    from core.pays import pays_societe

    carburant = en["carburant"]
    km_fin, source_km = km_reference_carburant(ex)
    km_achat = ex.kilometrage_achat
    km = max(km_fin - int(km_achat), 0) if km_achat is not None else 0

    conso, source_conso = ex.consommation_estimee, "saisie"
    if not conso:
        moyenne = Fuel.consommation_moyenne_all(ex)
        conso, source_conso = (moyenne, "pleins") if moyenne and moyenne > 0 else (None, None)

    pays = pays_societe(getattr(ex, "societe", None))
    historique = prix_historique_vehicule(ex, pays)
    prix, source_prix = ex.prix_carburant_estime, "saisie"
    if not prix:
        if historique.get("prix"):
            prix, source_prix = historique["prix"], "historique"
        elif carburant["quantite"] > 0:
            prix, source_prix = (carburant["ttc"] / carburant["quantite"]).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP), "pleins"
        else:
            prix, source_prix = PRIX_CARBURANT_DEFAUT, "defaut"

    res = {"km": km, "km_achat": km_achat, "km_creation": km_fin, "source_km": source_km,
           "consommation": conso, "source_consommation": source_conso,
           "prix": prix, "source_prix": source_prix, "historique": historique, "litres_encodes": ZERO,
           "litres_total": ZERO, "litres": ZERO, "ttc": ZERO, "ht": ZERO, "taux_tva": None, "calculable": False}
    if km_achat is None or not conso or not km:
        return res

    # Pleins éventuellement encodés sur la période achat → création (évite de les compter deux fois)
    encodes = Fuel.objects.filter(voiture_exemplaire=ex, kilometrage_fuel__gt=int(km_achat),
                                  kilometrage_fuel__lte=km_fin).aggregate(t=Sum("litres"))["t"] or ZERO
    taux = Decimal(str(Fuel.TVA_CARBURANT.get(pays, 21)))
    litres_total = r2(Decimal(km) * Decimal(conso) / Decimal("100"))
    litres = max(r2(litres_total - Decimal(encodes)), ZERO)
    ttc = r2(litres * Decimal(prix))
    ht = r2(ttc * Decimal("100") / (Decimal("100") + taux))
    res.update({"litres_encodes": r2(encodes), "litres_total": litres_total, "litres": litres,
                "ttc": ttc, "ht": ht, "taux_tva": taux, "calculable": True})
    return res


# ------------------------------------------------------------------
# Maintenances
# ------------------------------------------------------------------
def maintenances(ex):
    from facture.models import Facture

    from facture.services import couts_revient_maintenances
    from maintenance.models import Maintenance

    # 1) Factures internes émises (maintenances de nos véhicules facturées à notre société)
    internes, total_internes = [], ZERO
    for f in (Facture.objects.filter(voiture_exemplaire=ex, client_est_societe=True, statut=Facture.Statut.EMISE)
              .prefetch_related("lines", "maintenances").order_by("-issue_date")):
        c = f.couts_internes()
        internes.append({"facture": f, **c})
        total_internes += c["total"]

    # 2) Maintenances internes (atelier) sans facture émise : coût de revient
    #    (une maintenance déjà sur une facture émise est soit comptée au point 1,
    #    soit refacturée à un client : elle n'est pas reprise ici)
    atelier, total_atelier = [], ZERO
    a_chiffrer = list(Maintenance.objects.filter(voiture_exemplaire=ex)
                      .exclude(factures__statut=Facture.Statut.EMISE)
                      .order_by("-date_intervention"))
    couts = couts_revient_maintenances(a_chiffrer)   # calcul groupé (rapide)
    for m in a_chiffrer:
        c = couts.get(m.pk) or {"total": ZERO}
        if c["total"] <= 0:
            continue
        atelier.append({"maintenance": m, **c})
        total_atelier += c["total"]

    externes, total_externes = [], ZERO
    try:
        from maintenance.maintenance_externe.models import MaintenanceExterne
        for m in MaintenanceExterne.objects.filter(voiture_exemplaire=ex).select_related("garage").order_by("-date_facture"):
            externes.append(m)
            total_externes += Decimal(m.total_htva or 0)
    except Exception:
        pass

    # Carrosserie externe facturée : coût = reste à charge HTVA (après prise en charge de l'assurance)
    carrosseries, total_carrosseries = [], ZERO
    try:
        from maintenance.maintenance_externe.models import CarrosserieExterne
        for c in (CarrosserieExterne.objects.filter(voiture_exemplaire=ex, facture_date__isnull=False)
                  .select_related("carrossier").order_by("-facture_date")):
            carrosseries.append(c)
            total_carrosseries += c.reste_a_charge_htva
    except Exception:
        pass

    # Liste unique (factures internes + atelier + garages), la plus récente d'abord
    lignes = []
    for e in internes:
        f = e["facture"]
        types = [m.type_maintenance for m in f.maintenances.all()]
        lignes.append({"date": f.issue_date, "piece": f.numero or "—", "facture": f,
                       "origine": "facture", "code": types[0] if types else "", "pieces": e["pieces"], "main_oeuvre": e["main_oeuvre"], "total": e["total"]})
    for e in atelier:
        m = e["maintenance"]
        lignes.append({"date": m.date_intervention, "piece": m.get_type_maintenance_display() or "—",
                       "origine": "atelier", "code": m.type_maintenance, "pieces": e["pieces"], "main_oeuvre": e["main_oeuvre"], "total": e["total"]})
    for m in externes:
        lignes.append({"date": m.date_facture, "piece": m.numero_facture or "—", "garage": m.garage,
                       "type": m.get_type_maintenance_display(), "origine": "externe", "code": m.type_maintenance,
                       "pieces": r2(m.pieces_htva), "main_oeuvre": r2(m.main_oeuvre_htva), "total": r2(m.total_htva)})
    for c in carrosseries:
        reste = r2(c.reste_a_charge_htva)
        lignes.append({"date": c.facture_date, "piece": c.facture_numero or "—", "garage": c.carrossier,
                       "type": _("Carrosserie"), "origine": "carrosserie", "code": "CARROSSERIE_EXTERNE",
                       "pieces": r2(Decimal(c.pieces_htva or 0) + Decimal(c.peinture_htva or 0)),
                       "main_oeuvre": r2(c.main_oeuvre_htva), "total": reste,
                       "assurance": c.prise_en_charge_assurance})
    lignes.sort(key=lambda l: _jour(l["date"]) or date.min, reverse=True)

    return {
        "lignes": lignes,
        "total_pieces": r2(sum((l["pieces"] for l in lignes), ZERO)),
        "total_main_oeuvre": r2(sum((l["main_oeuvre"] for l in lignes), ZERO)),
        "nb": len(lignes),
        "internes": internes, "total_internes": r2(total_internes + total_atelier),
        "total_factures_internes": r2(total_internes),
        "atelier": atelier, "total_atelier": r2(total_atelier),
        "externes": externes, "total_externes": r2(total_externes + total_carrosseries),
        "carrosseries": carrosseries, "total_carrosseries": r2(total_carrosseries),
        "total": r2(total_internes + total_atelier + total_externes + total_carrosseries),
    }


# ------------------------------------------------------------------
# Coûts annuels (assurance, taxe de circulation, vignettes…)
# ------------------------------------------------------------------
def couts_annuels(ex, aujourdhui=None):
    from .models import CoutAnnuelVehicule as C

    aujourdhui = aujourdhui or timezone.localdate()
    debut = date_depart(ex)
    lignes_saisies = list(ex.couts_annuels.all())
    annees = sorted({a for a in range(debut.year, aujourdhui.year + 1)} | {l.annee for l in lignes_saisies}, reverse=True)

    par_annee = []
    total = ZERO
    for annee in annees:
        lignes = [{"objet": l, "type": l.type_cout, "libelle": l.get_type_cout_display(),
                   "detail": " – ".join(x for x in (l.get_pays_display() if l.pays else "", l.libelle) if x),
                   "montant": r2(l.montant), "defaut": False}
                  for l in lignes_saisies if l.annee == annee]
        types_saisis = {l["type"] for l in lignes}

        # Mois de détention dans l'année (prorata des montants par défaut)
        m_debut = debut.month if annee == debut.year else 1
        m_fin = aujourdhui.month if annee == aujourdhui.year else 12
        mois = max(m_fin - m_debut + 1, 0) if debut.year <= annee <= aujourdhui.year else 0

        for type_cout, defaut in ((C.Type.ASSURANCE, ex.assurance), (C.Type.TAXE_CIRCULATION, ex.taxe_roulage)):
            if type_cout not in types_saisis and defaut and mois:
                montant = r2(Decimal(defaut) * mois / 12)
                lignes.append({"objet": None, "type": type_cout, "libelle": C.Type(type_cout).label,
                               "detail": _("montant annuel par défaut (%(mois)s/12 mois)") % {"mois": mois},
                               "montant": montant, "defaut": True, "annuel": r2(defaut)})
        sous_total = r2(sum((l["montant"] for l in lignes), ZERO))
        total += sous_total
        par_annee.append({"annee": annee, "lignes": lignes, "total": sous_total, "mois": mois})
    return {"annees": par_annee, "total": r2(total), "debut": debut}


# ------------------------------------------------------------------
# Locations
# ------------------------------------------------------------------
def locations(ex):
    from voiture.voiture_location.models import Location

    liste = list(Location.objects.filter(voiture_exemplaire=ex)
                 .select_related("societe__adresse", "instructeur").prefetch_related("boxes")
                 .order_by("-date_debut"))
    return {
        "liste": liste,
        "nb": len(liste),
        "htva": r2(sum((l.prix_htva for l in liste), ZERO)),
        "tvac": r2(sum((l.prix_tvac for l in liste), ZERO)),
        "km": sum((l.kilometrage or 0 for l in liste)),
    }


# ------------------------------------------------------------------
# Synthèse
# ------------------------------------------------------------------
def vente_emise(ex):
    """Facture de vente émise du véhicule (module voiture_vente), sinon None."""
    try:
        return ex.ventes.filter(statut="EMISE").order_by("-date_vente").first()
    except Exception:
        return None


def kilometres_parcourus(ex, vente=None):
    """
    (km de départ, km de fin, source du départ) des kilomètres parcourus depuis l'achat.
    Départ : kilométrage d'achat ; s'il n'est pas renseigné, premier kilométrage connu du véhicule (création de la
    fiche, sinon plus petit kilométrage des pleins / maintenances) – et non 0, qui compterait tout le compteur
    alors que les coûts ne sont suivis que depuis l'achat (coût au km sous-estimé).
    Fin : kilométrage de vente si le véhicule est vendu, sinon kilométrage châssis ; s'il manque, le plus grand
    kilométrage relevé (pleins, recharges, maintenances).
    """
    if ex.kilometrage_achat is not None:
        depart, source = int(ex.kilometrage_achat), "achat"
    else:
        depart, source = km_reference_carburant(ex)
        source = "premier_releve"
    if vente and vente.kilometrage_vente:
        fin = int(vente.kilometrage_vente)
    else:
        fin = int(ex.kilometres_chassis or 0)
        if not fin:
            from django.db.models import Max
            from fuel.models import Fuel
            from maintenance.models import Maintenance
            from recharge.models import Electricite
            releves = [
                Fuel.objects.filter(voiture_exemplaire=ex).aggregate(m=Max("kilometrage_fuel"))["m"],
                Electricite.objects.filter(voiture_exemplaire=ex).aggregate(m=Max("kilometrage_electricite"))["m"],
                Maintenance.objects.filter(voiture_exemplaire=ex).aggregate(m=Max("kilometres_chassis"))["m"],
            ]
            fin = max([int(v) for v in releves if v] or [0])
    return depart, max(fin, depart), source


def rentabilite(ex):
    vente = vente_emise(ex)
    acquisition = {
        "prix_achat": r2(ex.prix_achat),
        "taxe_mise_en_circulation": r2(ex.taxe_mise_en_circulation),
        "frais_achat": r2(ex.frais_achat),
    }
    # Financement : crédit (+ intérêts échus) ; leasing / renting : loyers échus au lieu du prix d'achat
    financement = None
    fv = getattr(ex, "financement", None) if hasattr(ex, "financement") else None
    if fv is not None:
        from .financement import cout_rentabilite
        financement = cout_rentabilite(fv)
        financement["objet"] = fv
        if financement["remplace_prix"]:
            acquisition["prix_achat"] = ZERO
        acquisition["loyers"] = r2(financement["lignes"].get("loyers"))
        acquisition["interets"] = r2(financement["lignes"].get("interets"))
    acquisition["total"] = r2(sum(acquisition.values(), ZERO))

    km_depart, km_fin, source_km_depart = kilometres_parcourus(ex, vente)
    km = max(km_fin - km_depart, 0)

    en = energie(ex)
    # Carburant non encodé : estimation ajoutée aux coûts d'énergie (HTVA)
    estimation = carburant_estime(ex, en)
    if estimation["ht"] > 0:
        en["carburant_estime"] = {"label": _("Carburant non encodé (estimation)"), "quantite": estimation["litres"],
                                  "unite": "L", "ht": estimation["ht"], "ttc": estimation["ttc"], "nb": 0,
                                  "estimation": True}
    total_energie = r2(sum((l["ht"] for l in en.values()), ZERO))
    mt = maintenances(ex)
    # Véhicule vendu : plus de coûts annuels après la date de vente
    an = couts_annuels(ex, aujourdhui=vente.date_vente if vente else None)
    loc = locations(ex)

    frais_vente = r2(vente.frais_vente_htva) if vente else ZERO
    utilisation = r2(total_energie + mt["total"] + an["total"])
    cout_total = r2(acquisition["total"] + utilisation + frais_vente)
    # Valeur de revente : prix de vente réel, sinon valeur encodée, sinon estimation automatique (décote)
    revente_auto = None
    if vente:
        valeur_revente = r2(vente.prix_htva)
    elif ex.valeur_revente:
        valeur_revente = r2(ex.valeur_revente)
    else:
        revente_auto = ex.estimation_revente()
        valeur_revente = r2(revente_auto["valeur"]) if revente_auto else ZERO
    cout_net = r2(cout_total - valeur_revente)
    resultat = r2(loc["htva"] - cout_net)

    par_km = lambda x: (Decimal(x) / km).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) if km else None

    return {
        "acquisition": acquisition,
        "financement": financement,
        "energie": en,
        "carburant_estime": estimation,
        "total_energie": total_energie,
        "maintenances": mt,
        "couts_annuels": an,
        "locations": loc,
        "utilisation": utilisation,
        "cout_total": cout_total,
        "valeur_revente": valeur_revente,
        "revente_auto": revente_auto,
        "vente": ({"objet": vente, "numero": vente.numero, "date": vente.date_vente, "prix_htva": r2(vente.prix_htva),
                   "frais": frais_vente, "km": vente.kilometrage_vente} if vente else None),
        "frais_vente": frais_vente,
        "cout_net": cout_net,
        "resultat": resultat,
        "km": km,
        "km_depart": km_depart,
        "km_fin": km_fin,
        "source_km_depart": source_km_depart,
        "par_km": {
            "energie": par_km(total_energie),
            "maintenances": par_km(mt["total"]),
            "annuels": par_km(an["total"]),
            "utilisation": par_km(utilisation),
            "total": par_km(cout_total),
            "revente": par_km(valeur_revente),
            "cout_net": par_km(cout_net),
            "revenus": par_km(loc["htva"]),
            "net": par_km(resultat),
        },
    }


# ------------------------------------------------------------------
# Seuil de rentabilité (VTC / taxi, location) : revenus HTVA à réaliser par jour, semaine, mois, an
# ------------------------------------------------------------------
def seuil(ex, r, jours_semaine=None, semaines_an=None, km_jour=None, aujourdhui=None):
    """
    Coûts fixes par an = (coûts annuels + acquisition − valeur de revente) / années de détention ;
    coût variable au km = (énergie + maintenances) / km parcourus. Revenus réels : locations (HTVA).
    Hypothèses par défaut : jours / semaines (core/seuil_rentabilite.py), km par jour = km parcourus par an
    ramenés aux jours travaillés.
    """
    from core.seuil_rentabilite import JOURS_SEMAINE, SEMAINES_AN, seuil as calcul
    aujourdhui = aujourdhui or timezone.localdate()
    fin = r["vente"]["date"] if r.get("vente") else aujourdhui
    annees = max((fin - date_depart(ex)).days / 365.25, 1 / 12)
    a = Decimal(str(annees))
    fixes_an = (r["couts_annuels"]["total"] + r["acquisition"]["total"] + r.get("frais_vente", ZERO)
                - r["valeur_revente"]) / a
    km = r["km"] or 0
    cout_km = (r["total_energie"] + r["maintenances"]["total"]) / Decimal(km) if km else ZERO
    jours_an = (jours_semaine or JOURS_SEMAINE) * (semaines_an or SEMAINES_AN)
    if km_jour is None and km:
        km_jour = int(km / annees / jours_an)
    revenus_an = r["locations"]["htva"] / a if r["locations"]["htva"] else None
    reel = ({"annee": revenus_an, "mois": revenus_an / 12, "jour": revenus_an / Decimal(str(jours_an)),
             "semaine": revenus_an / Decimal(str(jours_an)) * Decimal(str(jours_semaine or JOURS_SEMAINE))}
            if revenus_an else None)
    res = calcul(max(fixes_an, ZERO), cout_km, jours_semaine, semaines_an, km_jour, reel=reel)
    res["annees_detention"] = round(annees, 1)
    return res
