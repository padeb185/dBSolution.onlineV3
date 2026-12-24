"""
Enregistrement d'un plein hors formulaire web (API de l'application CarsCosts pour les sociétés).

Mêmes règles que fuel.views.ajouter_fuel_all : le kilométrage ne peut pas reculer, les litres ne dépassent pas le
réservoir, le véhicule reçoit le nouveau kilométrage (et ses valeurs de retour arrière), le plein garde les
kilométrages d'avant, une ligne est ajoutée au journal des utilisateurs.
"""
from datetime import datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_date, parse_datetime
from django.utils.translation import gettext as _


def _decimal(valeur, champ, erreurs, minimum=None):
    if valeur in (None, ""):
        erreurs[champ] = _("Ce champ est obligatoire.")
        return None
    try:
        d = Decimal(str(valeur).replace(",", "."))
    except (InvalidOperation, ValueError):
        erreurs[champ] = _("Nombre invalide.")
        return None
    if not d.is_finite() or (minimum is not None and d < minimum):
        erreurs[champ] = _("Valeur trop petite.")
        return None
    return d


def _date(valeur, erreurs):
    if valeur in (None, ""):
        return timezone.now()
    d = parse_datetime(str(valeur))
    if d is None:
        jour = parse_date(str(valeur))
        if jour is None:
            erreurs["date"] = _("Date invalide.")
            return None
        d = datetime.combine(jour, timezone.localtime().time().replace(microsecond=0))
    if timezone.is_naive(d):
        d = timezone.make_aware(d)
    if d > timezone.now() + timedelta(days=1):
        erreurs["date"] = _("La date ne peut pas être dans le futur.")
        return None
    return d


def enregistrer_plein(utilisateur, societe, vehicule, donnees):
    """Crée le plein et met le véhicule à jour. Lève ValidationError({champ: message}) si une valeur est refusée."""
    from core.pays import pays_societe
    from recharge.models import NiveauReservoir
    from utilisateurs.models import UserLog
    from .models import Fuel, TypeCarburant

    erreurs = {}
    litres = _decimal(donnees.get("litres"), "litres", erreurs, Decimal("0.01"))
    prix = _decimal(donnees.get("prix_refuelling"), "prix_refuelling", erreurs, Decimal("0"))
    try:
        km = int(str(donnees.get("kilometrage_fuel")).strip())
    except (TypeError, ValueError):
        km = None
        erreurs["kilometrage_fuel"] = _("Indiquez le kilométrage.")
    type_carburant = donnees.get("type_carburant") or ""
    if type_carburant not in TypeCarburant.values:
        erreurs["type_carburant"] = _("Type de carburant inconnu.")
    pays = donnees.get("pays") or pays_societe(societe)
    if pays not in dict(Fuel.PAYS_CHOICES):
        erreurs["pays"] = _("Pays inconnu.")
    niveau = donnees.get("niveau_restant") or ""
    if niveau and niveau not in NiveauReservoir.values:
        erreurs["niveau_restant"] = _("Niveau inconnu.")
    jour = _date(donnees.get("date"), erreurs)
    complet = donnees.get("plein_complet", True)
    if isinstance(complet, str):
        complet = complet.strip().lower() not in ("", "0", "false", "non", "no")
    station = (donnees.get("nom_station") or "").strip()[:100]

    capacite = getattr(getattr(vehicule, "voiture_modele", None), "taille_reservoir", None)
    if litres is not None and capacite and litres > capacite:
        erreurs["litres"] = _("La quantité saisie (%(litres)s L) dépasse la capacité du réservoir (%(max)s L).") % {
            "litres": litres, "max": capacite}

    with transaction.atomic():
        vehicule = type(vehicule).objects.select_for_update().get(pk=vehicule.pk)
        ancien_chassis = vehicule.kilometres_chassis or 0
        if km is not None and km < 0:
            erreurs["kilometrage_fuel"] = _("Le kilométrage ne peut pas être négatif.")
        elif km is not None and km < ancien_chassis:
            erreurs["kilometrage_fuel"] = _("Le kilométrage ne peut pas être inférieur au kilométrage actuel du "
                                            "véhicule (%(km)s km).") % {"km": ancien_chassis}
        if erreurs:
            raise ValidationError(erreurs)

        ancien_moteur = vehicule.kilometres_moteur or 0
        ancien_boite = vehicule.kilometres_boite or 0
        ancien_embrayage = vehicule.kilometres_embrayage or 0

        vehicule.kilometres_rollback = ancien_chassis
        vehicule.kilometres_moteur_rollback = ancien_moteur
        vehicule.kilometres_boite_rollback = ancien_boite
        vehicule.kilometres_embrayage_rollback = ancien_embrayage
        vehicule.kilometres_chassis = km
        vehicule.date_derniere_intervention = timezone.localtime(timezone.now()).date()
        vehicule.update_kilometres()
        vehicule.save(update_fields=[
            "kilometres_chassis", "date_derniere_intervention", "kilometres_rollback", "kilometres_moteur_rollback",
            "kilometres_boite_rollback", "kilometres_embrayage_rollback", "kilometres_moteur", "kilometres_boite",
            "kilometres_embrayage", "variation_kilometres",
        ])

        plein = Fuel(
            societe=societe, utilisateur=utilisateur, voiture_exemplaire=vehicule,
            immatriculation=vehicule.immatriculation or "", type_carburant=type_carburant,
            kilometrage_fuel=km, kilometrage_variation=km - ancien_chassis,
            kilometres_chassis=ancien_chassis, kilometres_moteur=ancien_moteur, kilometres_boite=ancien_boite,
            kilometres_embrayage=ancien_embrayage,
            nom_station=station or None, date=jour, litres=litres, niveau_restant=niveau, plein_complet=bool(complet),
            prix_refuelling=prix,
            prix_litre=(prix / litres).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP),
            pays=pays, remarques=(donnees.get("remarques") or "").strip() or None,
        )
        plein.save()
        UserLog.objects.create(utilisateur=utilisateur,
                               action=f"Ajout de carburant - {vehicule.immatriculation}"[:255])
    return plein
