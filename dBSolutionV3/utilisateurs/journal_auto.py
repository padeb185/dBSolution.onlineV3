"""
Journal automatique des actions (« Dernières activités » du tableau de bord).

Chaque requête qui modifie des données (POST, PUT, PATCH, DELETE réussis) d'un utilisateur connecté est écrite
dans UserLog (date et heure, utilisateur, action) :
  - les enregistrements créés / modifiés / supprimés pendant la requête sont relevés par les signaux
    post_save / post_delete → « Création – Remorque : Q-ABC-123 » (+ « et N autre(s) enregistrement(s) ») ;
  - si la vue a déjà écrit son propre UserLog (texte plus précis), rien n'est ajouté ;
  - si rien n'a été enregistré (action sans écriture en base), la page est notée : « Action : <page> ».
Les écritures techniques (sessions, notifications, monitoring, alertes, jetons…) sont ignorées.
"""
import logging
from contextvars import ContextVar

logger = logging.getLogger(__name__)

_journal = ContextVar("journal_actions", default=None)

METHODES = {"POST", "PUT", "PATCH", "DELETE"}
MAX_LIGNES = 3

# Applications / modèles techniques : jamais journalisés
APPS_EXCLUES = {
    "sessions", "admin", "contenttypes", "auth", "monitoring", "notifications", "otp_totp", "otp_static",
    "django_otp", "two_factor", "authtoken", "django_celery_beat", "guardian", "messages", "staticfiles",
}
MODELES_EXCLUS = {("utilisateurs", "userlog")}
# Chemins sans intérêt pour le journal (connexion, langue, rafraîchissements automatiques)
CHEMINS_EXCLUS = ("/i18n/", "/login", "/logout", "/account/", "/api/", "/static/", "/media/", "/__reload__",
                  "/notifications/", "/monitoring/")


def _exclu(sender):
    meta = getattr(sender, "_meta", None)
    if meta is None or meta.auto_created:
        return True
    return meta.app_label in APPS_EXCLUES or (meta.app_label, meta.model_name) in MODELES_EXCLUS


def _noter(type_action, instance):
    journal = _journal.get()
    if journal is None:
        return
    try:
        sender = type(instance)
        if sender.__name__ == "UserLog":
            journal["explicite"] = True
            return
        if _exclu(sender):
            return
        libelle = str(sender._meta.verbose_name).capitalize()
        try:
            objet = str(instance)[:90]
        except Exception:
            objet = ""
        journal["lignes"].append((type_action, libelle, objet))
    except Exception:
        logger.debug("journal_auto", exc_info=True)


def _sur_save(sender, instance, created, raw=False, update_fields=None, **kwargs):
    if raw:
        return
    # Connexion : seule la date de dernière connexion change
    if update_fields and set(update_fields) <= {"last_login"}:
        return
    _noter("Création" if created else "Modification", instance)


def _sur_delete(sender, instance, **kwargs):
    _noter("Suppression", instance)


def brancher():
    from django.db.models.signals import post_delete, post_save
    post_save.connect(_sur_save, dispatch_uid="journal_auto_save")
    post_delete.connect(_sur_delete, dispatch_uid="journal_auto_delete")


def _texte_actions(lignes):
    """Regroupe par (type, modèle) en gardant l'ordre ; 3 lignes maximum."""
    groupes = {}
    for type_action, libelle, objet in lignes:
        g = groupes.setdefault((type_action, libelle), [])
        if objet and objet not in g:
            g.append(objet)
        elif not objet:
            g.append("")
    textes = []
    for (type_action, libelle), objets in list(groupes.items())[:MAX_LIGNES]:
        t = f"{type_action} – {libelle}"
        nommes = [o for o in objets if o]
        if nommes:
            t += f" : {nommes[0]}"
        if len(objets) > 1:
            t += f" (+ {len(objets) - 1} autre(s))"
        textes.append(t[:255])
    reste = len(groupes) - MAX_LIGNES
    if reste > 0 and textes:
        textes[-1] = (textes[-1] + f" ; + {reste} autre(s) type(s) d'enregistrement")[:255]
    return textes


def _page(request):
    m = getattr(request, "resolver_match", None)
    if m is None:
        return request.path
    nom = (m.url_name or "").replace("_", " ").strip()
    espace = (m.namespace or "").split(":")[-1].replace("_", " ").strip()
    return " – ".join(x for x in (espace.capitalize(), nom) if x) or request.path


class JournalActionsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        actif = (request.method in METHODES and user is not None and user.is_authenticated
                 and not any(c in request.path for c in CHEMINS_EXCLUS))
        if not actif:
            return self.get_response(request)
        jeton = _journal.set({"lignes": [], "explicite": False})
        try:
            response = self.get_response(request)
            journal = _journal.get()
        finally:
            _journal.reset(jeton)
        try:
            if response.status_code < 400 and not journal["explicite"]:
                from .models import UserLog
                textes = _texte_actions(journal["lignes"]) or [f"Action : {_page(request)}"[:255]]
                for t in textes:
                    UserLog.objects.create(utilisateur=user, action=t)
        except Exception:
            logger.exception("Journal automatique des actions")
        return response
