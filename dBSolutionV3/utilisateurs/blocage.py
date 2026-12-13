"""
Blocage / déblocage manuel d'un utilisateur par la direction (sa société) ou un administrateur (tous les tenants).

Un compte bloqué ne peut plus se connecter et ses sessions en cours sont fermées à la requête suivante
(PublicSchemaModelBackend.user_can_authenticate). Le déblocage lève aussi le blocage temporaire
dû à trop de tentatives de connexion (securite_connexion).
"""
from django.utils import timezone
from django.utils.translation import gettext as _

from . import securite_connexion as sc
from .models import UserLog, Utilisateur

ROLE_DIRECTION = "direction"


def _emails(utilisateur):
    return {e.strip().lower() for e in (utilisateur.email, utilisateur.email_entreprise) if e}


def blocage_temporaire(utilisateur):
    """Secondes restantes du blocage automatique (trop de tentatives), 0 sinon."""
    try:
        return max([sc.secondes_blocage_compte(e) for e in _emails(utilisateur)] or [0])
    except Exception:
        return 0


def refus_blocage(acteur, cible):
    """Message d'erreur si `acteur` ne peut pas bloquer / débloquer `cible`, sinon None."""
    if not (acteur and acteur.is_authenticated):
        return _("Accès refusé")
    if acteur.pk == cible.pk:
        return _("Vous ne pouvez pas bloquer votre propre compte.")
    if acteur.is_superuser:
        return None
    if getattr(acteur, "role", None) != ROLE_DIRECTION:
        return _("Accès refusé")
    if cible.is_superuser:
        return _("Seul un administrateur peut bloquer un administrateur.")
    if not acteur.societe_id or acteur.societe_id != cible.societe_id:
        return _("Accès refusé")
    return None


def _log(acteur, texte):
    try:
        UserLog.objects.create(utilisateur=acteur, action=texte[:255])
    except Exception:
        pass


def bloquer(acteur, cible, motif=""):
    erreur = refus_blocage(acteur, cible)
    if erreur:
        return erreur
    motif = (motif or "").strip()[:255]
    Utilisateur.objects.filter(pk=cible.pk).update(
        bloque=True, bloque_le=timezone.now(), bloque_par=acteur, motif_blocage=motif)
    cible.bloque, cible.motif_blocage = True, motif
    _log(acteur, f"Blocage de {cible.prenom} {cible.nom} ({cible.email})" + (f" – {motif}" if motif else ""))
    return None


def debloquer(acteur, cible):
    erreur = refus_blocage(acteur, cible)
    if erreur:
        return erreur
    Utilisateur.objects.filter(pk=cible.pk).update(bloque=False, bloque_le=None, bloque_par=None, motif_blocage="")
    cible.bloque = False
    for email in _emails(cible):
        try:
            sc.debloquer_compte(email)
        except Exception:
            pass
    _log(acteur, f"Déblocage de {cible.prenom} {cible.nom} ({cible.email})")
    return None
