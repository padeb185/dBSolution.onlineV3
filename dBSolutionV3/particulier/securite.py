"""Sécurité de connexion de l'application des particuliers.

- Une session par appareil (SessionAppareil) : jeton d'accès court (PARTICULIERS_ACCES_MINUTES) et jeton de
  renouvellement tournant à durée glissante (PARTICULIERS_RENOUVELLEMENT_JOURS). Seules les empreintes SHA-256
  sont enregistrées. La réutilisation d'un ancien jeton de renouvellement (vol probable) révoque la session.
- Toutes les sessions tombent dès que le mot de passe change, quel que soit le moyen (application, web, admin).
- Blocage progressif par compte après 5 échecs (1 min, 2, 4… jusqu'à 1 h), en plus de la limite par IP.
- Code à 6 chiffres envoyé par e-mail pour un appareil jamais utilisé par le compte.
"""
import hashlib
import hmac
import ipaddress
import logging
import math
import secrets
import time
from datetime import timedelta

from django.conf import settings
from django.core.cache import caches
from django.core.mail import send_mail
from django.utils import timezone, translation
from django.utils.translation import gettext as _
from django_tenants.utils import schema_context
from rest_framework import exceptions
from rest_framework.authentication import BaseAuthentication, TokenAuthentication, get_authorization_header

log = logging.getLogger(__name__)

SEUIL_ECHECS = 5
ATTENTE_MAX = 3600
DUREE_CODE = 600
ESSAIS_CODE = 5
GRACE_RENOUVELLEMENT = 20       # secondes : deux renouvellements simultanés du même appareil


def _h(valeur):
    return hashlib.sha256(valeur.encode()).hexdigest()


def _cache():
    return caches["securite"]


def _schema():
    from .api.base import schema_particuliers
    return schema_particuliers()


def empreinte_mdp(user):
    """Change dès que le mot de passe change (le hachage stocké change)."""
    return _h("mdp:%s:%s" % (user.pk, user.password or ""))


def duree_acces():
    return timedelta(minutes=getattr(settings, "PARTICULIERS_ACCES_MINUTES", 30))


def duree_renouvellement():
    return timedelta(days=getattr(settings, "PARTICULIERS_RENOUVELLEMENT_JOURS", 60))


def ip_client(request):
    brute = (request.META.get("HTTP_X_FORWARDED_FOR") or "").split(",")[0].strip() or request.META.get("REMOTE_ADDR")
    try:
        return str(ipaddress.ip_address(brute)) if brute else None
    except ValueError:
        return None


def lire_appareil(donnees):
    """{"id": identifiant aléatoire créé par l'application, "nom": "iPhone 15", "plateforme": "ios"} ou None."""
    a = donnees.get("appareil") if hasattr(donnees, "get") else None
    if not isinstance(a, dict):
        return None
    ident = str(a.get("id") or "").strip()
    if not (16 <= len(ident) <= 64):
        return None
    return {"id": ident, "nom": str(a.get("nom") or "")[:100], "plateforme": str(a.get("plateforme") or "")[:10]}


# ------------------------------------------------------------------ Sessions
def _jetons():
    return "a." + secrets.token_urlsafe(32), "r." + secrets.token_urlsafe(48)


def _reponse(session, acces, renouvellement):
    return {"acces": acces, "acces_expire": session.acces_expire.isoformat(),
            "renouvellement": renouvellement, "renouvellement_expire": session.renouvellement_expire.isoformat(),
            "session": session.pk}


def creer_session(user, appareil, request):
    """Nouvelle session pour cet appareil (remplace une session encore ouverte du même appareil)."""
    from rest_framework.authtoken.models import Token
    from .models import SessionAppareil
    maintenant = timezone.now()
    acces, renouvellement = _jetons()
    with schema_context(_schema()):
        SessionAppareil.objects.filter(utilisateur=user, appareil_id=appareil["id"], revoque_le__isnull=True).update(
            revoque_le=maintenant, motif_revocation="nouvelle_connexion")
        session = SessionAppareil.objects.create(
            utilisateur=user, appareil_id=appareil["id"], nom=appareil["nom"], plateforme=appareil["plateforme"],
            empreinte_acces=_h(acces), acces_expire=maintenant + duree_acces(),
            empreinte_renouvellement=_h(renouvellement), renouvellement_expire=maintenant + duree_renouvellement(),
            empreinte_mdp=empreinte_mdp(user), ip=ip_client(request))
    Token.objects.filter(user=user).delete()          # ancien jeton permanent (versions précédentes)
    return _reponse(session, acces, renouvellement)


def session_valide(session, user, maintenant=None):
    maintenant = maintenant or timezone.now()
    return (session.revoque_le is None and session.renouvellement_expire > maintenant and user.is_active
            and not getattr(user, "bloque", False) and hmac.compare_digest(session.empreinte_mdp, empreinte_mdp(user)))


def revoquer(sessions, motif):
    return sessions.filter(revoque_le__isnull=True).update(revoque_le=timezone.now(), motif_revocation=motif[:30])


def renouveler(jeton, request):
    """Échange un jeton de renouvellement contre une nouvelle paire. Lève AuthenticationFailed sinon."""
    from .models import SessionAppareil
    h = _h(jeton or "")
    maintenant = timezone.now()
    with schema_context(_schema()):
        session = SessionAppareil.objects.filter(empreinte_renouvellement=h).first()
        if session is None:
            ancienne = SessionAppareil.objects.filter(renouvellement_precedent=h, revoque_le__isnull=True).first()
            if ancienne is not None:
                if (maintenant - ancienne.derniere_activite).total_seconds() < GRACE_RENOUVELLEMENT:
                    # renouvellement concurrent : l'application relit ses jetons
                    raise ExceptionDejaRenouvele(_("Renouvellement déjà effectué."), code="deja_renouvele")
                revoquer(SessionAppareil.objects.filter(pk=ancienne.pk), "reutilisation")
                alerter(ancienne.utilisateur, "session_revoquee", ancienne.nom or ancienne.plateforme)
                log.warning("Jeton de renouvellement réutilisé : session %s révoquée", ancienne.pk)
            raise exceptions.AuthenticationFailed(_("Session expirée : reconnectez-vous."), code="session_expiree")
        user = session.utilisateur
        if not session_valide(session, user, maintenant):
            revoquer(SessionAppareil.objects.filter(pk=session.pk), "invalide")
            raise exceptions.AuthenticationFailed(_("Session expirée : reconnectez-vous."), code="session_expiree")
        acces, renouvellement = _jetons()
        session.renouvellement_precedent = h
        session.empreinte_acces = _h(acces)
        session.empreinte_renouvellement = _h(renouvellement)
        session.acces_expire = maintenant + duree_acces()
        session.renouvellement_expire = maintenant + duree_renouvellement()
        session.derniere_activite = maintenant
        session.ip = ip_client(request) or session.ip
        session.save(update_fields=["renouvellement_precedent", "empreinte_acces", "empreinte_renouvellement",
                                    "acces_expire", "renouvellement_expire", "derniere_activite", "ip"])
        return _reponse(session, acces, renouvellement)


class ExceptionDejaRenouvele(exceptions.APIException):
    status_code = 409


class AuthentificationAppareil(BaseAuthentication):
    """« Authorization: Bearer a.… » (sessions par appareil). Accepte encore « Token … » des anciennes versions
    tant que PARTICULIERS_JETONS_ANCIENS est vrai."""

    def authenticate(self, request):
        auth = get_authorization_header(request).split()
        if not auth:
            return None
        mot = auth[0].lower()
        if mot == b"token":
            if getattr(settings, "PARTICULIERS_JETONS_ANCIENS", True):
                return TokenAuthentication().authenticate(request)
            raise exceptions.AuthenticationFailed(_("Session expirée : reconnectez-vous."), code="session_expiree")
        if mot != b"bearer" or len(auth) != 2:
            return None
        from .models import SessionAppareil
        jeton = auth[1].decode("latin-1")
        maintenant = timezone.now()
        session = SessionAppareil.objects.select_related("utilisateur").filter(empreinte_acces=_h(jeton)).first()
        if session is None or session.acces_expire <= maintenant:
            raise exceptions.AuthenticationFailed(_("Jeton expiré."), code="jeton_expire")
        user = session.utilisateur
        if not session_valide(session, user, maintenant):
            revoquer(SessionAppareil.objects.filter(pk=session.pk), "invalide")
            raise exceptions.AuthenticationFailed(_("Session expirée : reconnectez-vous."), code="session_expiree")
        if (maintenant - session.derniere_activite).total_seconds() > 300:
            SessionAppareil.objects.filter(pk=session.pk).update(derniere_activite=maintenant)
        return user, session

    def authenticate_header(self, request):
        return 'Bearer realm="api"'


# ------------------------------------------------------------------ Blocage progressif par compte
def _cle_echecs(email):
    return "app_echecs:" + _h((email or "").strip().lower())


def attente(email):
    """Secondes avant de pouvoir réessayer (0 : pas de blocage)."""
    d = _cache().get(_cle_echecs(email))
    reste = (d or {}).get("jusqua", 0) - time.time()
    return math.ceil(reste) if reste > 0 else 0


def noter_echec(email, user=None):
    cle = _cle_echecs(email)
    d = _cache().get(cle) or {"n": 0, "jusqua": 0}
    d["n"] += 1
    if d["n"] >= SEUIL_ECHECS:
        d["jusqua"] = time.time() + min(60 * 2 ** (d["n"] - SEUIL_ECHECS), ATTENTE_MAX)
        if d["n"] == SEUIL_ECHECS and user is not None:
            alerter(user, "echecs", "")
    _cache().set(cle, d, 24 * 3600)


def effacer_echecs(email):
    _cache().delete(_cle_echecs(email))


# ------------------------------------------------------------------ Code de vérification (nouvel appareil)
def verification_requise(user, appareil):
    """Code demandé si le compte a déjà utilisé l'application ailleurs et jamais sur cet appareil."""
    if not getattr(settings, "PARTICULIERS_CODE_NOUVEL_APPAREIL", True):
        return False
    from .models import SessionAppareil
    with schema_context(_schema()):
        sessions = SessionAppareil.objects.filter(utilisateur=user)
        return sessions.exists() and not sessions.filter(appareil_id=appareil["id"]).exists()


def lancer_verification(user, appareil, request):
    code = "%06d" % secrets.randbelow(10 ** 6)
    defi = secrets.token_urlsafe(24)
    _cache().set("app_defi:" + _h(defi), {"user": str(user.pk), "code": _h(defi + code), "essais": 0,
                                          "appareil": appareil, "limite": time.time() + DUREE_CODE}, DUREE_CODE)
    with translation.override(_langue(user) or translation.get_language()):
        _envoyer_code(user, appareil, code)
    return defi


def _envoyer_code(user, appareil, code):
    envoyer(user, "code_appareil",
            _("CarsCosts : code de connexion %(code)s") % {"code": code},
            _("Une connexion à votre compte est demandée depuis un nouvel appareil (%(appareil)s).\n\n"
              "Votre code : %(code)s\n\nIl est valable 10 minutes. Si vous n'êtes pas à l'origine de cette "
              "demande, ne communiquez pas ce code et changez votre mot de passe.")
            % {"appareil": appareil["nom"] or appareil["plateforme"] or "?", "code": code})


def verifier_code(defi, code):
    """Renvoie (id de l'utilisateur, appareil) si le code est bon ; lève ValidationError sinon."""
    cle = "app_defi:" + _h(defi or "")
    d = _cache().get(cle)
    if not d or d["limite"] < time.time():
        raise exceptions.ValidationError({"code": _("Code expiré : reconnectez-vous pour en recevoir un nouveau.")})
    if hmac.compare_digest(d["code"], _h((defi or "") + (code or "").strip())):
        _cache().delete(cle)
        return d["user"], d["appareil"]
    d["essais"] += 1
    if d["essais"] >= ESSAIS_CODE:
        _cache().delete(cle)
        raise exceptions.ValidationError({"code": _("Trop d'essais : reconnectez-vous pour recevoir un nouveau code.")})
    _cache().set(cle, d, max(1, int(d["limite"] - time.time())))
    raise exceptions.ValidationError({"code": _("Code incorrect.")})


def masquer_email(email):
    nom, _sep, domaine = (email or "").partition("@")
    return (nom[:2] + "•••@" + domaine) if domaine else ""


# ------------------------------------------------------------------ E-mails de sécurité
def _langue(user):
    from .models import PreferencesParticulier
    try:
        with schema_context(_schema()):
            return PreferencesParticulier.objects.filter(utilisateur=user).values_list("langue", flat=True).first()
    except Exception:
        return None


def envoyer(user, type_, sujet, texte):
    from .journal import noter
    if not getattr(user, "email", ""):
        return False
    corps = "%s\n\n%s\n\n%s" % (_("Bonjour %(prenom)s,") % {"prenom": getattr(user, "prenom", "") or ""},
                                texte, _("L'équipe CarsCosts"))
    try:
        send_mail(sujet, corps, None, [user.email])
        ok, erreur = True, ""
    except Exception as e:
        log.exception("E-mail de sécurité non envoyé à %s", user.pk)
        ok, erreur = False, str(e)[:500]
    with schema_context(_schema()):
        noter("email", type_, user, sujet, ok, destinataire=user.email, erreur=erreur)
    return ok


def alerter(user, type_, appareil):
    with translation.override(_langue(user) or translation.get_language()):
        if type_ == "echecs":
            sujet = _("CarsCosts : tentatives de connexion échouées")
            texte = _("Plusieurs tentatives de connexion à votre compte ont échoué. Les essais sont "
                      "temporairement bloqués. Si ce n'était pas vous, changez votre mot de passe.")
        else:   # session_revoquee
            sujet = _("CarsCosts : un appareil a été déconnecté par sécurité")
            texte = _("Une utilisation suspecte de la connexion de l'appareil « %(appareil)s » a été détectée : "
                      "il a été déconnecté. Si vous ne vous êtes pas reconnecté récemment, changez votre "
                      "mot de passe.") % {"appareil": appareil or "?"}
        envoyer(user, type_, sujet, texte)
