"""
Configuration de la licence choisie par la direction (libre-service) : nombre d'utilisateurs, modules,
périodicité. Validation, prix simulé et application à la société.

Règles :
  - utilisateurs : au moins le nombre de comptes actifs (sinon désactiver d'abord des comptes), au moins 1,
    au plus TarifLicence.utilisateurs_max_libre_service ;
  - modules : codes de societe.modules.MODULES ; les dépendances sont ajoutées d'office
    (ex. Paie → Comptabilité) ; désactiver un module masque ses pages, ses données sont conservées ;
  - prix convenu (prix_mensuel_personnalise) ou modification en ligne bloquée par l'administrateur
    (LicenceSociete.libre_service_bloque) : pas de libre-service (contact CarsCosts).
"""
from django.utils.translation import gettext as _

from .models import PeriodeLicence, TarifLicence
from .prix import detail_prix, modules_factures, tarif_pour


def nb_utilisateurs_actifs(societe):
    from utilisateurs.models import Utilisateur
    return Utilisateur.objects.filter(societe=societe, is_active=True).exclude(is_superuser=True).count()


def actuelle(societe, licence=None):
    return {"utilisateurs": int(getattr(societe, "max_utilisateurs", 0) or 0),
            "modules": modules_factures(societe),
            "periode": getattr(licence, "periode", None) or PeriodeLicence.MENSUELLE}


def refus_libre_service(societe, licence, tarif=None):
    """Message si la direction ne peut pas modifier elle-même sa licence, sinon None."""
    from . import stripe_api
    tarif = tarif or TarifLicence.courant()
    if not tarif.libre_service:
        return _("La modification de la licence en ligne n'est pas ouverte. Contactez CarsCosts.")
    if licence is not None and licence.prix_mensuel_personnalise is not None:
        return _("Votre licence a un prix convenu avec CarsCosts : contactez-nous pour la modifier.")
    if licence is not None and licence.libre_service_bloque:
        return _("Votre licence est gérée par CarsCosts : contactez-nous pour la modifier.")
    if not stripe_api.configure():
        return _("Le paiement en ligne n'est pas encore configuré. Contactez CarsCosts.")
    return None


def avec_dependances(codes):
    from societe.modules import DEPENDANCES, TOUS
    choisis = {c for c in codes if c in TOUS}
    change = True
    while change:
        change = False
        for c in list(choisis):
            for d in DEPENDANCES.get(c, []):
                if d not in choisis:
                    choisis.add(d)
                    change = True
    return [c for c in TOUS if c in choisis]


def valider(societe, donnees, tarif=None):
    """donnees : {"utilisateurs": "5", "modules": [...], "periode": "mensuelle"} (formulaire).
    Retourne (configuration, erreurs)."""
    tarif = tarif or TarifLicence.courant()
    erreurs = []
    try:
        n = int(str(donnees.get("utilisateurs") or "").strip())
    except ValueError:
        n = 0
        erreurs.append(_("Indiquez un nombre d'utilisateurs."))
    actifs = nb_utilisateurs_actifs(societe)
    if n < max(actifs, 1):
        erreurs.append(_("Au moins %(n)s utilisateur(s) : c'est le nombre de comptes actifs de votre société. "
                         "Désactivez d'abord des comptes pour réduire le nombre d'utilisateurs.") % {"n": max(actifs, 1)})
    if n > tarif.utilisateurs_max_libre_service:
        erreurs.append(_("Au-delà de %(n)s utilisateurs, contactez CarsCosts.") % {"n": tarif.utilisateurs_max_libre_service})
    periode = donnees.get("periode") or PeriodeLicence.MENSUELLE
    if periode not in PeriodeLicence.values:
        erreurs.append(_("Choisissez une licence mensuelle ou annuelle."))
        periode = PeriodeLicence.MENSUELLE
    modules = avec_dependances(donnees.get("modules") or [])
    return {"utilisateurs": n, "modules": modules, "periode": periode}, erreurs


def prix(config, tarif=None, societe=None):
    """Prix d'une configuration ; avec `societe`, son tarif particulier s'applique."""
    tarif = tarif_pour(societe, tarif) if societe is not None else (tarif or TarifLicence.courant())
    return detail_prix(tarif, config["utilisateurs"], config["modules"], config["periode"])


def appliquer_a_la_societe(societe, config):
    """Enregistre le nombre d'utilisateurs et les modules (tous cochés → None : tous les modules)."""
    from societe.models import Societe
    from societe.modules import TOUS
    modules = None if set(config["modules"]) >= set(TOUS) else list(config["modules"])
    Societe.objects.filter(pk=societe.pk).update(max_utilisateurs=config["utilisateurs"], modules=modules)
    societe.max_utilisateurs, societe.modules = config["utilisateurs"], modules


def donnees_simulateur(tarif, taux_tva):
    """Données du simulateur de prix (JavaScript) : prix unitaires mensuels HT et règles."""
    from societe.modules import DEPENDANCES, MODULES
    from .prix import arrondi
    particuliers = {str(k): v for k, v in (tarif.prix_par_module or {}).items()}
    return {
        "base": str(arrondi(tarif.prix_base_mensuel)),
        "utilisateur": str(arrondi(tarif.prix_utilisateur_mensuel)),
        "modules": {c: str(arrondi(particuliers.get(c, tarif.prix_module_mensuel))) for c in MODULES},
        "dependances": DEPENDANCES,
        "remise": str(tarif.remise_annuelle),
        "remise_commerciale": str(getattr(tarif, "remise_pourcentage", 0) or 0),
        "tva": str(taux_tva or 0),
        "devise": tarif.devise,
    }
