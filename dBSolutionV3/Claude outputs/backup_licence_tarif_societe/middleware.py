"""
Licence en lecture seule (délai de grâce dépassé) : les modifications (POST, PUT, PATCH, DELETE) sont
refusées dans les pages de la société, avec un message ; la consultation reste possible.
Toujours permis : page Licence (paiement), connexion / déconnexion, langue, API, admin, superadministrateurs.
"""
from django.contrib import messages
from django.shortcuts import redirect
from django.utils.translation import gettext as _

METHODES_LECTURE = ("GET", "HEAD", "OPTIONS", "TRACE")
CHEMINS_PERMIS = ("/licence/", "/connexion/", "/logout/", "/i18n/", "/api/", "/admin/", "/static/", "/media/",
                  "/totp/", "/compte/mot-de-passe/")


def chemin_permis(path):
    return any(p in (path or "") for p in CHEMINS_PERMIS)


class LicenceLectureSeuleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method not in METHODES_LECTURE and not chemin_permis(request.path):
            user = getattr(request, "user", None)
            if user is not None and user.is_authenticated and not user.is_superuser:
                from dBSolutionV3.middleware.modules_tenant import societe_de
                from .etat import etat_societe
                societe = societe_de(request)
                if societe is not None and etat_societe(societe).lecture_seule:
                    messages.error(request, _("Votre compte est en lecture seule : la licence n'est pas payée. "
                                              "Les données restent consultables ; renouvelez la licence pour "
                                              "les modifier."))
                    if request.headers.get("x-requested-with") == "XMLHttpRequest":
                        from django.http import JsonResponse
                        return JsonResponse({"error": _("Compte en lecture seule (licence non payée).")}, status=403)
                    return redirect(request.META.get("HTTP_REFERER") or "utilisateurs:dashboard")
        return self.get_response(request)
