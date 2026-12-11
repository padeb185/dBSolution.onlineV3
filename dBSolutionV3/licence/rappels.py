"""
Rappels de licence par e-mail (direction de la société, ou e-mail de facturation), une seule fois par échéance.

    J-30, J-7, J-1   avant la date de fin : renouvellement automatique annoncé (montant, date)
                     ou, sans prélèvement automatique, invitation à payer ;
    paiement refusé  au moment où Stripe signale l'échec (webhook) ;
    grâce            le lendemain de la date de fin non payée (date du passage en lecture seule) ;
    lecture seule    le jour où l'accès passe en consultation seule.

Commande quotidienne : python manage.py rappels_licences
"""
import logging

from django.conf import settings
from django.core.mail import EmailMessage
from django.db import IntegrityError, transaction
from django.utils import formats, translation
from django.utils.translation import gettext as _

from . import etat as E
from .models import LicenceSociete, RappelLicence

log = logging.getLogger(__name__)

JOURS_AVANT = (30, 7, 1)


def _lien():
    return getattr(settings, "SITE_URL", "").rstrip("/") + "/connexion/"


def _envoyer(licence, type_, echeance, sujet, texte):
    """Envoie une fois (licence, type, échéance) ; retourne True si envoyé."""
    from .services import emails_facturation
    adresses = emails_facturation(licence)
    if not adresses:
        return False
    try:
        with transaction.atomic():
            RappelLicence.objects.create(licence=licence, type=type_, echeance=echeance,
                                         destinataires=", ".join(adresses))
    except IntegrityError:
        return False
    corps = "%s\n\n%s\n\n%s\n%s\n\n%s" % (_("Bonjour,"), texte, _("Page Licence de votre compte :"), _lien(),
                                          _("L'équipe CarsCosts"))
    try:
        EmailMessage(f"[CarsCosts] {sujet}", corps, settings.DEFAULT_FROM_EMAIL, adresses).send()
    except Exception:
        log.exception("Rappel de licence non envoyé (%s, %s)", licence.pk, type_)
        RappelLicence.objects.filter(licence=licence, type=type_, echeance=echeance).delete()
        return False
    return True


def _montant(licence):
    from .prix import prix_societe
    d = prix_societe(licence.societe)
    return f"{formats.number_format(d['montant'], 2)} {d['devise']}"


def rappel_echec(licence, facture_id, lien_facture=""):
    with translation.override(getattr(settings, "LANGUAGE_CODE", "fr")):
        texte = _("Le paiement de la licence CarsCosts de %(societe)s n'a pas abouti. Stripe va réessayer "
                  "automatiquement ; vous pouvez aussi mettre à jour votre moyen de paiement depuis la page "
                  "Licence.") % {"societe": licence.societe.nom}
        if lien_facture:
            texte += "\n\n" + _("Facture : %(lien)s") % {"lien": lien_facture}
        return _envoyer(licence, "echec", facture_id or "echec", _("Paiement de la licence refusé"), texte)


def rappels_du_jour(licence, aujourd_hui=None):
    """Rappels à envoyer aujourd'hui pour une licence ; met à jour « lecture seule depuis »."""
    from datetime import date
    aujourd_hui = aujourd_hui or date.today()
    et = E.etat_societe(licence.societe, aujourd_hui)
    envoyes = 0
    if et.code in (E.LIBRE, E.SANS_DATE) or et.date_fin is None:
        return 0
    fin = formats.date_format(et.date_fin, "SHORT_DATE_FORMAT")
    cle = et.date_fin.isoformat()
    societe = licence.societe.nom
    if et.code in (E.ACTIVE, E.ESSAI) and et.jours_restants in JOURS_AVANT:
        if et.renouvellement_auto:
            sujet = _("Renouvellement de votre licence le %(date)s") % {"date": fin}
            texte = _("La licence CarsCosts de %(societe)s sera renouvelée le %(date)s. Le montant de %(montant)s "
                      "HT sera prélevé automatiquement avec le moyen de paiement enregistré.") % {
                "societe": societe, "date": fin, "montant": _montant(licence)}
        elif et.code == E.ESSAI:
            sujet = _("Fin de votre période d'essai le %(date)s") % {"date": fin}
            texte = _("La période d'essai de CarsCosts pour %(societe)s se termine le %(date)s. Choisissez une "
                      "licence mensuelle ou annuelle sur la page Licence pour continuer sans interruption.") % {
                "societe": societe, "date": fin}
        else:
            sujet = _("Votre licence se termine le %(date)s") % {"date": fin}
            texte = _("La licence CarsCosts de %(societe)s se termine le %(date)s et aucun prélèvement automatique "
                      "n'est actif. Renouvelez-la sur la page Licence (carte ou prélèvement SEPA).") % {
                "societe": societe, "date": fin}
        envoyes += _envoyer(licence, f"j-{et.jours_restants}", cle, sujet, texte)
    elif et.code == E.GRACE:
        fin_grace = formats.date_format(et.fin_grace, "SHORT_DATE_FORMAT")
        envoyes += _envoyer(licence, "grace", cle, _("Licence expirée : régularisez avant le %(date)s") % {
            "date": fin_grace},
            _("La licence CarsCosts de %(societe)s est arrivée à échéance le %(fin)s sans paiement. L'accès reste "
              "normal jusqu'au %(grace)s ; ensuite, les données ne pourront plus être que consultées (rien n'est "
              "supprimé).") % {"societe": societe, "fin": fin, "grace": fin_grace})
    elif et.code == E.LECTURE_SEULE:
        if licence.lecture_seule_depuis is None:
            LicenceSociete.objects.filter(pk=licence.pk).update(lecture_seule_depuis=aujourd_hui)
            licence.lecture_seule_depuis = aujourd_hui
        envoyes += _envoyer(licence, "lecture_seule", cle, _("Votre compte CarsCosts est en lecture seule"),
                            _("Faute de paiement, le compte CarsCosts de %(societe)s est passé en lecture seule : "
                              "les données restent consultables mais ne peuvent plus être modifiées. Tout redevient "
                              "modifiable dès le paiement de la licence.") % {"societe": societe})
    return envoyes


def tache_quotidienne(aujourd_hui=None):
    total = 0
    with translation.override(getattr(settings, "LANGUAGE_CODE", "fr")):
        for licence in LicenceSociete.objects.filter(facturation_active=True).select_related("societe"):
            try:
                total += rappels_du_jour(licence, aujourd_hui)
            except Exception:
                log.exception("Rappels de licence : erreur pour %s", licence.pk)
    return total
