"""
Vérification des identifiants en AJAX sur la page de connexion :
indique si l'e-mail et le mot de passe sont corrects et si l'utilisateur
a un TOTP configuré (le champ « code TOTP » n'est alors affiché qu'à ce moment).

Protection contre le brute-force : voir securite_connexion (6 adresses e-mail inconnues par IP,
5 mots de passe et 5 codes TOTP par compte, puis blocage temporaire).
"""
from django.http import JsonResponse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from django_tenants.utils import get_public_schema_name, schema_context

from . import securite_connexion as sc
from .models import Utilisateur


def message_blocage(secondes):
    return _("Trop de tentatives. Connexion bloquée pendant %(n)s min. Vous pouvez aussi réinitialiser votre mot de passe "
             "(« Mot de passe oublié ? »).") % {"n": sc.minutes(secondes)}


@never_cache
@require_POST
def verifier_identifiants(request):
    email = (request.POST.get("email") or "").strip().lower()
    password = request.POST.get("password") or ""

    if not email or not password:
        return JsonResponse({"ok": False, "totp": False, "message": ""})

    bloque = sc.secondes_blocage(request, email)
    if bloque:
        return JsonResponse({"ok": False, "totp": False, "bloque": True, "secondes": bloque,
                             "message": message_blocage(bloque)}, status=429)

    with schema_context(get_public_schema_name() or "public"):
        utilisateur = (
            Utilisateur.objects.filter(email__iexact=email).only(
                "id", "email", "prenom", "email_entreprise", "password", "is_active", "bloque", "totp_enabled", "totp_secret",
                "societe_id"
            ).first()
        )
        ok = bool(utilisateur and utilisateur.check_password(password))

        if not ok:
            duree = sc.echec_mot_de_passe(request, utilisateur, password) if utilisateur else sc.echec_email(request, email, password)
            bloque = duree or sc.secondes_blocage(request, email)
            if bloque:
                return JsonResponse({"ok": False, "totp": False, "bloque": True, "secondes": bloque,
                                     "message": message_blocage(bloque)}, status=429)
            return JsonResponse({
                "ok": False, "totp": False,
                "message": _("Adresse e-mail ou mot de passe incorrect."),
            })

    if not utilisateur.is_active:
        return JsonResponse({"ok": False, "totp": False, "message": _("Ce compte utilisateur est désactivé.")})
    if utilisateur.bloque:
        return JsonResponse({"ok": False, "totp": False, "message": _(
            "Ce compte utilisateur est bloqué. Contactez la direction de votre société.")})

    sc.mot_de_passe_valide(email)
    totp = bool(utilisateur.totp_enabled and utilisateur.totp_secret)
    return JsonResponse({
        "ok": True,
        "totp": totp,
        "essais_totp": sc.essais_totp_restants(email) if totp else None,
        "message": "" if totp else _(
            "Première connexion : vous configurerez votre code TOTP à l'étape suivante."
        ),
    })
