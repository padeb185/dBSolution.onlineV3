"""
Location du véhicule entre particuliers (sans plateforme) : contrat type, calculs, alertes et étapes.

Étapes : brouillon → en cours (véhicule remis : état des lieux de départ) → terminée (véhicule rendu : état
des lieux de retour, relevé kilométrique ajouté) ; annulée. Une location terminée peut être rouverte.

Calculs :
  • jours facturés : durée arrondie au jour supérieur (1 heure de tolérance), au moins 1 jour ;
  • montant de la location : prix × jours (tarif par jour) ou forfait ;
  • kilomètres supplémentaires : km parcourus − km inclus (0 km inclus : illimité) × prix du km supplémentaire ;
  • total dû : location + km supplémentaires + frais supplémentaires ; caution à rendre : caution − retenue ;
  • dommages au retour : montant des réparations (pièces + main-d'œuvre) ; à charge du locataire : tout, ou au plus
    la franchise si l'assurance couvre la location ; retenue proposée : dommages à charge + km supplémentaires
    + frais, dans la limite de la caution ; le reste est à réclamer au locataire.

Caution : attendue → reçue (date, virement ou espèces) → rendue (date, mode), en tout ou en partie (retenue avec
motif) ; statistiques des locations : revenus, occupation, cautions, réparations, bilan.

Conditions générales : texte type (articles ci-dessous, traduits), copié dans le contrat et modifiable.
Ce n'est pas un avis juridique : à adapter au besoin et à faire vérifier.
"""
import math
from datetime import date, timedelta
from decimal import Decimal

from django.utils import timezone
from django.utils.translation import gettext as _

ZERO = Decimal("0.00")
TOLERANCE = timedelta(hours=1)
AGE_MINIMUM_CONSEILLE = 21
ANNEES_PERMIS_CONSEILLEES = 2


def r2(v):
    return Decimal(v or 0).quantize(Decimal("0.01"))


# ------------------------------------------------------------------ Conditions générales types
def articles_conditions():
    return [
        (_("Objet"), _("Le loueur met le véhicule décrit dans le contrat à la disposition du locataire, pour la "
                       "période et au prix indiqués dans les conditions particulières. La location est conclue "
                       "directement entre particuliers, sans intermédiaire professionnel.")),
        (_("Conducteurs"), _("Seuls le locataire et les conducteurs additionnels nommés dans le contrat peuvent "
                             "conduire le véhicule. Ils doivent avoir un permis de conduire valable pour ce véhicule "
                             "pendant toute la location. Le véhicule ne peut être ni sous-loué ni prêté.")),
        (_("Utilisation"), _("Le locataire utilise le véhicule avec prudence et dans le respect du code de la "
                             "route. Sont interdits sans accord écrit du loueur : le transport rémunéré de personnes "
                             "ou de marchandises, les compétitions, le remorquage et la sortie du pays. La conduite "
                             "sous l'influence d'alcool ou de stupéfiants est interdite.")),
        (_("État des lieux"), _("Un état des lieux est établi ensemble et signé par les deux parties au départ et au "
                                "retour, photos à l'appui. Les dommages constatés au retour et non mentionnés au "
                                "départ sont à la charge du locataire, dans les limites prévues à l'article Assurance "
                                "et sinistre.")),
        (_("Kilomètres et carburant"), _("Les kilomètres parcourus au-delà des kilomètres inclus sont facturés au "
                                         "prix indiqué. Le véhicule est rendu selon la règle de carburant ou de "
                                         "recharge du contrat ; à défaut, le carburant ou la recharge manquants "
                                         "sont facturés au prix coûtant.")),
        (_("Restitution"), _("Le véhicule est rendu à la date, à l'heure et au lieu convenus, dans un état de "
                             "propreté normal, avec ses clés et ses documents. Un retard non accepté par le loueur "
                             "peut être facturé au prix d'une journée supplémentaire par jour entamé.")),
        (_("Caution"), _("La caution est versée au plus tard à la remise du véhicule. Elle est rendue au retour, "
                         "après déduction des sommes dues : dommages dans la limite de la franchise, kilomètres "
                         "supplémentaires, carburant, nettoyage, amendes et frais liés à la location.")),
        (_("Assurance et sinistre"), _("Le véhicule est assuré par le loueur auprès de l'assureur indiqué. En cas "
                                       "d'accident, le locataire remplit un constat amiable, prévient le loueur "
                                       "dans les 24 heures et lui remet tous les documents utiles. La franchise et "
                                       "les dommages non couverts par l'assurance, notamment en cas de faute grave "
                                       "ou d'usage interdit, sont à la charge du locataire.")),
        (_("Panne"), _("En cas de panne ou de voyant d'alerte, le locataire arrête le véhicule et prévient le "
                       "loueur. Il ne fait pas réparer le véhicule sans l'accord du loueur, sauf petite réparation "
                       "urgente remboursée sur présentation de la facture.")),
        (_("Amendes et frais"), _("Les amendes, péages, frais de stationnement et de fourrière pendant la location "
                                  "sont à la charge du locataire, qui accepte d'être désigné comme conducteur "
                                  "auprès des autorités.")),
        (_("Données personnelles"), _("Les coordonnées du locataire servent uniquement à l'exécution du contrat "
                                      "et ne sont pas transmises à des tiers, sauf aux assureurs et aux autorités "
                                      "si nécessaire.")),
        (_("Litiges"), _("Le contrat est régi par le droit du pays de résidence du loueur. Les parties cherchent "
                         "d'abord une solution à l'amiable ; à défaut, le litige est porté devant le tribunal "
                         "compétent.")),
    ]


def conditions_generales_types():
    return "\n\n".join(f"{i}. {titre}\n{texte}" for i, (titre, texte) in enumerate(articles_conditions(), 1))


# ------------------------------------------------------------------ Calculs
def jours_factures(loc):
    if not loc.date_debut or not loc.date_fin or loc.date_fin <= loc.date_debut:
        return None
    duree = loc.date_fin - loc.date_debut - TOLERANCE
    return max(1, math.ceil(duree.total_seconds() / 86400))


def calculer(loc):
    jours = jours_factures(loc)
    prix = Decimal(loc.prix or 0)
    if loc.tarif == "forfait":
        montant_location = prix
    else:
        montant_location = prix * jours if jours else ZERO
    km_parcourus = None
    if loc.km_depart is not None and loc.km_retour is not None and loc.km_retour >= loc.km_depart:
        km_parcourus = loc.km_retour - loc.km_depart
    km_supp = max(0, km_parcourus - loc.km_inclus) if km_parcourus is not None and loc.km_inclus else 0
    montant_km = Decimal(km_supp) * Decimal(loc.prix_km_supplementaire or 0)
    frais = Decimal(loc.frais_supplementaires or 0)
    caution = Decimal(loc.caution or 0) if loc.caution_mode != "aucune" else ZERO
    retard_heures = None
    if loc.date_retour_effective and loc.date_fin and loc.date_retour_effective > loc.date_fin + TOLERANCE:
        retard_heures = round((loc.date_retour_effective - loc.date_fin).total_seconds() / 3600, 1)
    total = montant_location + montant_km + frais
    # Dommages constatés au retour (montant des réparations)
    dommages = list(loc.dommages.all()) if loc.pk and not loc._state.adding else []
    total_dommages = sum((d.total for d in dommages), ZERO)
    a_charge = total_dommages
    if loc.franchise is not None and loc.assurance_location_autorisee:
        a_charge = min(total_dommages, Decimal(loc.franchise))
    du_retour = a_charge + montant_km + frais
    retenue = Decimal(loc.retenue_caution or 0)
    return {
        "jours": jours,
        "montant_location": r2(montant_location),
        "km_parcourus": km_parcourus,
        "km_supplementaires": km_supp,
        "montant_km_supplementaires": r2(montant_km),
        "frais_supplementaires": r2(frais),
        "total_du": r2(total),
        "caution": r2(caution),
        "caution_a_rendre": r2(max(caution - Decimal(loc.retenue_caution or 0), ZERO)),
        "prix_par_jour": r2(montant_location / jours) if jours else None,
        "prix_par_km": (total / km_parcourus).quantize(Decimal("0.001")) if km_parcourus else None,
        "retard_heures": retard_heures,
        "nombre_dommages": len(dommages),
        "total_dommages": r2(total_dommages),
        "dommages_a_charge": r2(a_charge),
        "du_au_retour": r2(du_retour),
        "retenue_proposee": r2(min(caution, du_retour)),
        "reste_a_reclamer": r2(max(du_retour - retenue, ZERO)) if du_retour else ZERO,
        "caution_statut": statut_caution(loc, caution),
    }


def statut_caution(loc, caution=None):
    """aucune | attendue | recue | rendue (en totalité) | retenue (en partie) | encaissee (en totalité)."""
    if caution is None:
        caution = Decimal(loc.caution or 0) if loc.caution_mode != "aucune" else ZERO
    if not caution:
        return "aucune"
    if not loc.caution_recue_le:
        return "attendue"
    if not loc.caution_rendue_le:
        return "recue"
    retenue = Decimal(loc.retenue_caution or 0)
    if not retenue:
        return "rendue"
    return "encaissee" if retenue >= caution else "retenue"


def age(jour_naissance, a_la_date):
    if not jour_naissance or not a_la_date:
        return None
    return a_la_date.year - jour_naissance.year - (
        (a_la_date.month, a_la_date.day) < (jour_naissance.month, jour_naissance.day))


def chevauchements(loc):
    """Autres locations actives du même véhicule sur la même période."""
    if not loc.date_debut or not loc.date_fin:
        return []
    qs = (loc.vehicule.locations.exclude(pk=loc.pk).exclude(statut__in=("annulee",))
          .filter(date_debut__lt=loc.date_fin, date_fin__gt=loc.date_debut))
    return list(qs)


def alertes(loc):
    """[{niveau: erreur|attention|info, message}] ; une erreur empêche la remise du véhicule."""
    res = []

    def a(niveau, message):
        res.append({"niveau": niveau, "message": message})

    if not loc.locataire_nom:
        a("erreur", _("Indiquez le nom du locataire."))
    if not loc.locataire_permis_numero:
        a("erreur", _("Indiquez le numéro du permis de conduire du locataire (vérifiez le permis original)."))
    if not loc.date_debut or not loc.date_fin:
        a("erreur", _("Indiquez le début et la fin de la location."))
    elif loc.date_fin <= loc.date_debut:
        a("erreur", _("La fin de la location doit être après le début."))
    if loc.km_depart is None:
        a("erreur", _("Indiquez le kilométrage au départ."))
    if loc.km_retour is not None and loc.km_depart is not None and loc.km_retour < loc.km_depart:
        a("erreur", _("Le kilométrage au retour est inférieur au kilométrage au départ."))
    autres = chevauchements(loc)
    if autres:
        a("erreur", _("Le véhicule est déjà loué sur cette période (contrat %(numero)s).")
          % {"numero": autres[0].numero or autres[0].pk})
    if not loc.prix:
        a("attention", _("Le prix de la location est à 0."))
    if not loc.assurance_location_autorisee:
        a("attention", _("Vérifiez avec votre assureur que votre contrat couvre la location à un tiers : beaucoup "
                         "de contrats excluent la location entre particuliers."))
    debut = loc.date_debut.date() if loc.date_debut else date.today()
    age_loc = age(loc.locataire_date_naissance, debut)
    if age_loc is not None and age_loc < AGE_MINIMUM_CONSEILLE:
        a("attention", _("Le locataire a moins de %(age)d ans : vérifiez que votre assurance le couvre.")
          % {"age": AGE_MINIMUM_CONSEILLE})
    anciennete = age(loc.locataire_permis_date, debut)
    if anciennete is not None and anciennete < ANNEES_PERMIS_CONSEILLEES:
        a("attention", _("Le permis du locataire a moins de %(n)d ans : vérifiez que votre assurance le couvre.")
          % {"n": ANNEES_PERMIS_CONSEILLEES})
    if loc.caution_mode == "aucune" or not loc.caution:
        a("info", _("Aucune caution : une caution au moins égale à la franchise est conseillée."))
    elif loc.franchise and loc.caution < loc.franchise:
        a("info", _("La caution est inférieure à la franchise de l'assurance."))
    if not loc.dommages_depart and not loc.etat_depart:
        a("info", _("Notez les dommages existants au départ et prenez des photos avec le locataire."))
    calc = calculer(loc)
    if calc["retard_heures"]:
        a("attention", _("Véhicule rendu avec %(h)s h de retard.") % {"h": calc["retard_heures"]})
    if loc.retenue_caution and loc.retenue_caution > calc["caution"]:
        a("erreur", _("La retenue dépasse la caution versée."))
    # Suivi de la caution
    if calc["caution"]:
        if loc.caution_rendue_le and not loc.caution_recue_le:
            a("erreur", _("Indiquez la date à laquelle la caution a été reçue avant sa restitution."))
        elif loc.caution_rendue_le and loc.caution_recue_le and loc.caution_rendue_le < loc.caution_recue_le:
            a("erreur", _("La caution ne peut pas être rendue avant d'avoir été reçue."))
        if loc.statut in ("en_cours", "terminee") and not loc.caution_recue_le:
            a("attention", _("Caution pas encore reçue : indiquez la date de réception."))
        if loc.statut in ("terminee", "annulee") and loc.caution_recue_le and not loc.caution_rendue_le:
            a("info", _("Pensez à rendre la caution : %(montant)s € à rendre.")
              % {"montant": f"{calc['caution_a_rendre']:.2f}"})
        if loc.retenue_caution and not (loc.retenue_motif or "").strip():
            a("attention", _("Indiquez le motif de la retenue sur la caution (dommages, kilomètres, frais)."))
    if calc["reste_a_reclamer"] and calc["total_dommages"]:
        a("info", _("Les sommes dues au retour dépassent la retenue : %(montant)s € restent à réclamer au locataire.")
          % {"montant": f"{calc['reste_a_reclamer']:.2f}"})
    return res


def etat(loc):
    al = alertes(loc)
    bloquant = any(x["niveau"] == "erreur" for x in al)
    return {
        "calcul": calcul_json(loc),
        "alertes": al,
        "peut_remettre": loc.statut == "brouillon" and not bloquant,
        "peut_cloturer": loc.statut == "en_cours" and loc.km_retour is not None and not bloquant,
        # caution et dommages modifiables aussi après le retour (restitution souvent quelques jours plus tard)
        "peut_gerer_caution": loc.statut != "brouillon" or bool(loc.caution_recue_le),
        "peut_gerer_dommages": loc.statut in ("en_cours", "terminee"),
    }


def calcul_json(loc):
    return {k: (str(v) if isinstance(v, Decimal) else v) for k, v in calculer(loc).items()}


# ------------------------------------------------------------------ Contrat prérempli
def numero_suivant(user, annee=None):
    from .models import LocationParticulier
    annee = annee or date.today().year
    n = LocationParticulier.objects.filter(vehicule__proprietaire=user, created_at__year=annee).count() + 1
    return f"LOC-{annee}-{n:03d}"


def dernier_compte(user):
    """(compte, BIC) du dernier contrat de location ou de vente de l'utilisateur, ("", "") sinon."""
    from .models import LocationParticulier, VenteParticulier
    loc = (LocationParticulier.objects.filter(vehicule__proprietaire=user).exclude(loueur_compte="")
           .order_by("-created_at").values_list("loueur_compte", "loueur_bic", "created_at").first())
    vente = (VenteParticulier.objects.filter(vehicule__proprietaire=user).exclude(vendeur_compte="")
             .order_by("-created_at").values_list("vendeur_compte", "vendeur_bic", "created_at").first())
    candidats = [c for c in (loc, vente) if c]
    if not candidats:
        return "", ""
    compte, bic, _quand = max(candidats, key=lambda c: c[2])
    return compte, bic


def proposition(user, vehicule):
    """Contrat type prérempli : véhicule, coordonnées du loueur (dernier contrat, sinon compte), assurance
    (dernier document « Assurance »), kilométrage actuel, conditions générales types."""
    from .models import LocationParticulier
    dernier = (LocationParticulier.objects.filter(vehicule__proprietaire=user)
               .exclude(loueur_nom="").order_by("-created_at").first())
    if dernier:
        loueur = {"loueur_nom": dernier.loueur_nom, "loueur_adresse": dernier.loueur_adresse,
                  "loueur_telephone": dernier.loueur_telephone, "loueur_email": dernier.loueur_email,
                  "loueur_compte": dernier.loueur_compte, "loueur_bic": dernier.loueur_bic}
    else:
        adresse = getattr(user, "adresse", None)
        loueur = {
            "loueur_nom": f"{getattr(user, 'prenom', '') or ''} {getattr(user, 'nom', '') or ''}".strip(),
            "loueur_adresse": f"{adresse.rue} {adresse.numero}\n{adresse.code_postal} {adresse.ville}".strip()
            if adresse else "",
            "loueur_telephone": getattr(user, "telephone", "") or "",
            "loueur_email": getattr(user, "email", "") or "",
            **dict(zip(("loueur_compte", "loueur_bic"), dernier_compte(user))),
        }
    assurance = vehicule.documents.filter(type="assurance").order_by("-date_expiration").first()
    reprise = dernier if dernier and dernier.vehicule_id == vehicule.pk else None
    debut = timezone.localtime().replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
    return {
        **loueur,
        "numero": numero_suivant(user),
        "date_debut": debut.isoformat(),
        "date_fin": (debut + timedelta(days=1)).isoformat(),
        "lieu_depart": loueur["loueur_adresse"].replace("\n", ", "),
        "lieu_retour": loueur["loueur_adresse"].replace("\n", ", "),
        "km_depart": vehicule.kilometrage_actuel,
        "assurance_assureur": assurance.organisme if assurance else "",
        "assurance_police": assurance.numero if assurance else "",
        "tarif": reprise.tarif if reprise else "jour",
        "prix": str(reprise.prix) if reprise else "0",
        "km_inclus": reprise.km_inclus if reprise else 0,
        "prix_km_supplementaire": str(reprise.prix_km_supplementaire) if reprise else "0",
        "caution": str(reprise.caution) if reprise else "0",
        "franchise": str(reprise.franchise) if reprise and reprise.franchise is not None else None,
        "assurance_location_autorisee": reprise.assurance_location_autorisee if reprise else False,
        "regle_carburant": reprise.regle_carburant if reprise else "meme_niveau",
        "niveau_depart": "plein",
        "nombre_cles": 1,
        "conditions_generales": reprise.conditions_generales if reprise and reprise.conditions_generales
        else conditions_generales_types(),
        "conditions_generales_types": conditions_generales_types(),
    }


# ------------------------------------------------------------------ Étapes
def remettre(loc):
    loc.statut = "en_cours"
    loc.save(update_fields=["statut", "updated_at"])


def cloturer(loc):
    """Véhicule rendu : statut terminé et relevé kilométrique du retour (sert au kilométrage du véhicule)."""
    from .models import ReleveKilometrique
    loc.statut = "terminee"
    if not loc.date_retour_effective:
        loc.date_retour_effective = timezone.now()
    loc.save(update_fields=["statut", "date_retour_effective", "updated_at"])
    if loc.km_retour is not None:
        jour = timezone.localtime(loc.date_retour_effective).date()
        if not ReleveKilometrique.objects.filter(vehicule=loc.vehicule, date=jour, kilometrage=loc.km_retour).exists():
            ReleveKilometrique.objects.create(vehicule=loc.vehicule, date=jour, kilometrage=loc.km_retour)


def rouvrir(loc):
    loc.statut = "en_cours"
    loc.save(update_fields=["statut", "updated_at"])


def annuler(loc):
    loc.statut = "annulee"
    loc.save(update_fields=["statut", "updated_at"])


# ------------------------------------------------------------------ Résumé (revenus des locations)
def resume(locations):
    """Locations terminées ou en cours : nombre, jours, kilomètres et revenus (location + km + frais)."""
    res = {"nombre": 0, "jours": 0, "km": 0, "revenus": ZERO, "par_annee": {}}
    for loc in locations:
        if loc.statut not in ("en_cours", "terminee"):
            continue
        c = calculer(loc)
        annee = (loc.date_debut or loc.created_at).year
        res["nombre"] += 1
        res["jours"] += c["jours"] or 0
        res["km"] += c["km_parcourus"] or 0
        res["revenus"] += c["total_du"]
        res["par_annee"][annee] = res["par_annee"].get(annee, ZERO) + c["total_du"]
    return {"nombre": res["nombre"], "jours": res["jours"], "km": res["km"], "revenus": str(r2(res["revenus"])),
            "par_annee": [{"annee": a, "revenus": str(r2(v))} for a, v in sorted(res["par_annee"].items())]}



# ------------------------------------------------------------------ Caution (après le retour)
CHAMPS_CAUTION = ("caution_recue_le", "caution_rendue_le", "caution_mode_restitution", "retenue_caution",
                  "retenue_motif")


def erreurs_caution(loc):
    """Contrôle de la caution avant enregistrement : {champ: message}."""
    caution = Decimal(loc.caution or 0) if loc.caution_mode != "aucune" else ZERO
    err = {}
    if not caution and (loc.caution_recue_le or loc.caution_rendue_le or loc.retenue_caution):
        err["caution"] = _("Ce contrat ne prévoit pas de caution.")
    if Decimal(loc.retenue_caution or 0) > caution:
        err["retenue_caution"] = _("La retenue dépasse la caution versée.")
    if loc.caution_rendue_le and not loc.caution_recue_le:
        err["caution_recue_le"] = _("Indiquez la date à laquelle la caution a été reçue avant sa restitution.")
    elif loc.caution_rendue_le and loc.caution_recue_le and loc.caution_rendue_le < loc.caution_recue_le:
        err["caution_rendue_le"] = _("La caution ne peut pas être rendue avant d'avoir été reçue.")
    if Decimal(loc.retenue_caution or 0) and not (loc.retenue_motif or "").strip():
        err["retenue_motif"] = _("Indiquez le motif de la retenue sur la caution (dommages, kilomètres, frais).")
    return err


# ------------------------------------------------------------------ Statistiques des locations
def statistiques(locations, annee=None, nb_vehicules=1):
    """
    Locations en cours ou terminées (rattachées à l'année de leur début) :
      - chiffres de l'année : nombre, jours, km, revenus, moyennes, taux d'occupation ;
      - cautions : reçues, retenues, encore à rendre ; dommages : réparations, à charge du locataire, reste à
        réclamer au locataire (au-delà de la retenue, une fois la caution clôturée ou sans caution) ;
      - séries : 12 mois de l'année, toutes les années, par véhicule.
    """
    aujourdhui = date.today()
    annee = annee or aujourdhui.year
    actives = [l for l in locations if l.statut in ("en_cours", "terminee")]
    lignes = []
    for loc in actives:
        jour = timezone.localtime(loc.date_debut).date() if loc.date_debut else loc.created_at.date()
        lignes.append((loc, jour, calculer(loc)))

    def vide():
        return {"nombre": 0, "jours": 0, "km": 0, "revenus": ZERO, "reparations": ZERO, "a_charge": ZERO,
                "retenues": ZERO, "cautions_recues": ZERO, "a_reclamer": ZERO, "nb_dommages": 0}

    def ajouter(acc, loc, c):
        acc["nombre"] += 1
        acc["jours"] += c["jours"] or 0
        acc["km"] += c["km_parcourus"] or 0
        acc["revenus"] += c["total_du"]
        acc["reparations"] += c["total_dommages"]
        acc["a_charge"] += c["dommages_a_charge"]
        acc["nb_dommages"] += c["nombre_dommages"]
        if c["total_dommages"] and (loc.caution_rendue_le or not c["caution"]):
            acc["a_reclamer"] += c["reste_a_reclamer"]
        if loc.caution_recue_le and c["caution"]:
            acc["cautions_recues"] += c["caution"]
            if loc.caution_rendue_le:
                acc["retenues"] += Decimal(loc.retenue_caution or 0)

    an, mois, annees, vehicules = vide(), {m: vide() for m in range(1, 13)}, {}, {}
    a_rendre, nb_a_rendre = ZERO, 0
    for loc, jour, c in lignes:
        annees.setdefault(jour.year, vide())
        ajouter(annees[jour.year], loc, c)
        if loc.caution_recue_le and not loc.caution_rendue_le and c["caution"]:
            a_rendre += c["caution_a_rendre"]
            nb_a_rendre += 1
        if jour.year != annee:
            continue
        ajouter(an, loc, c)
        ajouter(mois[jour.month], loc, c)
        v = vehicules.setdefault(loc.vehicule_id, {"vehicule": str(loc.vehicule_id), **vide(),
                                                   "libelle": " ".join(x for x in (loc.vehicule.marque, loc.vehicule.modele,
                                                                                   loc.vehicule.immatriculation) if x)})
        ajouter(v, loc, c)

    # Taux d'occupation : jours loués / jours de l'année écoulés (× véhicules)
    if annee == aujourdhui.year:
        jours_annee = (aujourdhui - date(annee, 1, 1)).days + 1
    else:
        jours_annee = (date(annee + 1, 1, 1) - date(annee, 1, 1)).days
    capacite = jours_annee * max(nb_vehicules, 1)
    occupation = min(Decimal(an["jours"]) * 100 / capacite, Decimal(100)).quantize(Decimal("0.1")) \
        if capacite and annee <= aujourdhui.year else None

    def js(acc):
        return {k: (str(r2(v)) if isinstance(v, Decimal) else v) for k, v in acc.items()}

    return {
        "annee": annee,
        "annees_disponibles": sorted(set(annees) | {aujourdhui.year}, reverse=True),
        **js(an),
        "revenu_moyen": str(r2(an["revenus"] / an["nombre"])) if an["nombre"] else None,
        "revenu_par_jour": str(r2(an["revenus"] / an["jours"])) if an["jours"] else None,
        "revenu_par_km": str((an["revenus"] / an["km"]).quantize(Decimal("0.001"))) if an["km"] else None,
        "taux_occupation": str(occupation) if occupation is not None else None,
        "nb_vehicules": nb_vehicules,
        "cautions_a_rendre": str(r2(a_rendre)),
        "nb_cautions_a_rendre": nb_a_rendre,
        "par_mois": [{"mois": m, **js(mois[m])} for m in range(1, 13)],
        "par_annee": [{"annee": a, **js(annees[a])} for a in sorted(annees)],
        "par_vehicule": sorted((js(v) for v in vehicules.values()), key=lambda v: -float(v["revenus"])),
    }
