"""
Limitation des tentatives de connexion (e-mail, mot de passe, code TOTP) et blocage temporaire.

Règles (fenêtre glissante de 15 minutes) :
- adresse e-mail inconnue : 6 essais par adresse IP, puis l'adresse IP est bloquée ;
- mot de passe incorrect : 5 essais par compte, puis le compte est bloqué temporairement ;
- code TOTP incorrect : 5 essais par compte, puis le compte est bloqué temporairement
  (le mot de passe était correct : l'utilisateur est invité à le changer) ;
- en plus, 20 échecs au total par adresse IP (tous comptes confondus) bloquent l'adresse IP.

Blocage progressif : 15 min, puis 30 min, 1 h, 2 h… (24 h au maximum) si les blocages se répètent
dans les 24 heures. Le compte n'est jamais désactivé définitivement (sinon un tiers pourrait bloquer
n'importe quel utilisateur) : il se débloque seul, ou tout de suite après une réinitialisation du mot
de passe (« Mot de passe oublié ? »), ou après une connexion réussie. Chaque blocage d'un compte est
journalisé (UserLog) et signalé par e-mail à l'utilisateur.

Les compteurs sont partagés par tous les processus du serveur (cache « securite » sur disque).
"""
import logging
import math
import time

from django.core.cache import InvalidCacheBackendError, caches
from django.urls import reverse
from django.utils import timezone

logger = logging.getLogger(__name__)

LIMITE_EMAIL = 6        # adresses e-mail inconnues, par adresse IP
LIMITE_MOT_DE_PASSE = 5  # mots de passe incorrects, par compte
LIMITE_TOTP = 5          # codes TOTP incorrects, par compte
LIMITE_IP = 20           # échecs au total, par adresse IP
FENETRE = 15 * 60        # durée de vie des compteurs (secondes)
BLOCAGE_BASE = 15 * 60   # premier blocage
BLOCAGE_MAX = 24 * 3600  # blocage le plus long
MEMOIRE_BLOCAGES = 24 * 3600  # période pendant laquelle les blocages successifs s'additionnent


def _cache():
    try:
        return caches["securite"]
    except InvalidCacheBackendError:  # configuration absente : cache par défaut
        return caches["default"]


def ip_client(request):
    # nginx (proxy_params : $proxy_add_x_forwarded_for) AJOUTE la vraie adresse du visiteur en DERNIER ;
    # les valeurs précédentes viennent du navigateur et peuvent être falsifiées.
    transmis = request.META.get("HTTP_X_FORWARDED_FOR", "")
    return (transmis.split(",")[-1].strip() if transmis else request.META.get("REMOTE_ADDR", "")) or "inconnue"


def _k(*parties):
    return "connexion:" + ":".join(str(p).strip().lower() for p in parties)


def _deja_compte(request, email, secret):
    """Même couple e-mail / mot de passe déjà compté (vérification en direct puis clic sur « Se connecter ») : ne compte qu'une fois."""
    import hashlib
    empreinte = hashlib.sha256(f"{email}\0{secret}".encode()).hexdigest()[:24]
    cle = _k("dernier", ip_client(request), email)
    if _cache().get(cle) == empreinte:
        return True
    _cache().set(cle, empreinte, FENETRE)
    return False


def _incr(cle):
    c = _cache()
    n = (c.get(cle) or 0) + 1
    c.set(cle, n, FENETRE)
    return n


def _bloquer(cle, duree):
    _cache().set(cle, time.time() + duree, duree)


def _reste(cle):
    fin = _cache().get(cle)
    return max(0, int(fin - time.time())) if fin else 0


def minutes(secondes):
    return max(1, math.ceil(secondes / 60))


# ------------------------------------------------------------------ état
def secondes_blocage(request, email=""):
    """Secondes restantes de blocage (adresse IP ou compte), 0 si la connexion est autorisée."""
    restes = [_reste(_k("bloc_ip", ip_client(request)))]
    if email:
        restes.append(_reste(_k("bloc_compte", email)))
    return max(restes)


def secondes_blocage_compte(email):
    """Secondes restantes du blocage temporaire d'un compte (trop de tentatives), 0 sinon."""
    return _reste(_k("bloc_compte", email)) if email else 0


def essais_totp_restants(email):
    return max(0, LIMITE_TOTP - (_cache().get(_k("totp", email)) or 0))


# ------------------------------------------------------------------ échecs
def _echec_ip(request):
    ip = ip_client(request)
    if _incr(_k("ip", ip)) >= LIMITE_IP:
        _bloquer(_k("bloc_ip", ip), BLOCAGE_BASE)


def echec_email(request, email="", mot_de_passe=""):
    """Adresse e-mail inconnue (aucun compte à bloquer : l'adresse IP est comptée)."""
    if email and _deja_compte(request, email, mot_de_passe):
        return
    ip = ip_client(request)
    if _incr(_k("email_inconnu", ip)) >= LIMITE_EMAIL:
        _bloquer(_k("bloc_ip", ip), BLOCAGE_BASE)
        _cache().delete(_k("email_inconnu", ip))
        logger.warning("Connexion : adresse IP %s bloquée (adresses e-mail inconnues)", ip)
    _echec_ip(request)


def echec_mot_de_passe(request, utilisateur, mot_de_passe=""):
    """Retourne la durée du blocage en secondes si le compte vient d'être bloqué, sinon 0."""
    if mot_de_passe and _deja_compte(request, utilisateur.email, mot_de_passe):
        return 0
    _echec_ip(request)
    if _incr(_k("mdp", utilisateur.email)) >= LIMITE_MOT_DE_PASSE:
        return _bloquer_compte(request, utilisateur, "mot_de_passe")
    return 0


def echec_totp(request, utilisateur):
    """Retourne le nombre d'essais restants (0 : compte bloqué)."""
    _echec_ip(request)
    n = _incr(_k("totp", utilisateur.email))
    if n >= LIMITE_TOTP:
        _bloquer_compte(request, utilisateur, "totp")
        return 0
    return LIMITE_TOTP - n


def _bloquer_compte(request, utilisateur, raison):
    c, email = _cache(), utilisateur.email
    rang = (c.get(_k("nb_blocages", email)) or 0) + 1
    c.set(_k("nb_blocages", email), rang, MEMOIRE_BLOCAGES)
    duree = min(BLOCAGE_BASE * 2 ** (rang - 1), BLOCAGE_MAX)
    _bloquer(_k("bloc_compte", email), duree)
    c.delete_many([_k("mdp", email), _k("totp", email)])
    logger.warning("Connexion : compte %s bloqué %s s (%s, IP %s)", email, duree, raison, ip_client(request))
    try:
        from .models import UserLog
        libelle = "mot de passe incorrect" if raison == "mot_de_passe" else "code TOTP incorrect"
        UserLog.objects.create(utilisateur=utilisateur,
                               action=f"Connexion bloquée {minutes(duree)} min ({libelle}) – IP {ip_client(request)}"[:255])
    except Exception:
        logger.exception("Journalisation du blocage impossible")
    _alerter(request, utilisateur, raison, duree)
    return duree


def _alerter(request, utilisateur, raison, duree):
    try:
        _alerter_par_email(request, utilisateur, raison, duree)
    except Exception:
        logger.exception("Alerte de blocage de connexion impossible")


def _alerter_par_email(request, utilisateur, raison, duree):
    from django.utils.translation import gettext as _
    from .securite_mdp import _envoyer, adresses_alerte, jeton_pas_moi, navigateur
    contexte = {
        "user": utilisateur, "raison": raison, "quand": timezone.localtime(),
        "ip": ip_client(request), "navigateur": navigateur(request),
        "minutes": minutes(duree),
        "essais": LIMITE_MOT_DE_PASSE if raison == "mot_de_passe" else LIMITE_TOTP,
        "lien_reinitialisation": request.build_absolute_uri(reverse("password_reset")),
        "lien_pas_moi": (request.build_absolute_uri(reverse("password_pas_moi", args=[jeton_pas_moi(utilisateur, "totp")]))
                         if raison == "totp" else ""),
    }
    _envoyer(_("CarsCosts – connexion temporairement bloquée"), "email_alerte_blocage", contexte,
             adresses_alerte(utilisateur))


# ------------------------------------------------------------------ remise à zéro
def reussite(request, email):
    """Connexion réussie : compteurs du compte remis à zéro."""
    _cache().delete_many([_k("mdp", email), _k("totp", email), _k("nb_blocages", email)])


def mot_de_passe_valide(email):
    """Mot de passe correct (étape TOTP à suivre) : le compteur de mots de passe repart de zéro."""
    _cache().delete(_k("mdp", email))


def debloquer_compte(email):
    """Après une réinitialisation ou un changement du mot de passe."""
    _cache().delete_many([_k("mdp", email), _k("totp", email), _k("nb_blocages", email), _k("bloc_compte", email)])
