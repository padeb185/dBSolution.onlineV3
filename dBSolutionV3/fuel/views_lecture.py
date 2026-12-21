"""Lecture d'un ticket / d'une photo de pompe ou de borne (voir fuel/lecture_ticket.py)."""
import logging

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils.translation import gettext as _

from .lecture_ticket import TAILLE_MAX, analyser_texte, claude_disponible, lire_avec_claude

log = logging.getLogger(__name__)


@login_required
def lire_ticket(request):
    # Le navigateur demande d'abord quel moteur utiliser (Claude côté serveur ou Tesseract.js local)
    if request.method == "GET":
        return JsonResponse({"claude": claude_disponible()})
    if request.method != "POST":
        return JsonResponse({"ok": False, "erreur": _("Méthode non autorisée.")}, status=405)

    type_plein = "recharge" if request.POST.get("type") == "recharge" else "fuel"
    texte = request.POST.get("texte") or ""
    image = request.FILES.get("image")
    try:
        if texte.strip():
            res = analyser_texte(texte, type_plein)
        elif image and claude_disponible():
            if image.size > TAILLE_MAX:
                return JsonResponse({"ok": False, "erreur": _("Photo trop volumineuse (5 Mo maximum).")}, status=400)
            res = lire_avec_claude(image.read(), image.content_type, type_plein)
        else:
            return JsonResponse({"ok": False, "erreur": _("Aucune photo ni texte à lire.")}, status=400)
    except Exception:
        log.exception("Lecture du ticket impossible")
        # « panne » : le navigateur relit alors la photo lui-même (Tesseract.js) quand c'est l'API Claude qui a échoué
        return JsonResponse({"ok": False, "panne": not texte.strip(),
                             "erreur": _("Lecture impossible : réessayez avec une photo plus nette.")}, status=502)
    trouve = any(res.get(k) for k in ("quantite", "prix_total", "date", "station"))
    return JsonResponse({"ok": trouve, **res,
                         "erreur": "" if trouve else _("Aucune valeur reconnue sur la photo.")})
