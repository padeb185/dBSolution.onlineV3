"""
Mesure d'audience interne (aucun service tiers : les données restent dans la base, schéma public).

Ce qui est compté, pour chaque page HTML affichée (GET, statut 200, hors fichiers, API, AJAX, admin et robots) :
- pages vues ;
- visites : une nouvelle visite commence après 30 minutes sans activité du même visiteur ;
- visiteurs uniques : un visiteur = une empreinte non réversible.

Consentement (cookie « cc_consent », posé par le bandeau cookies) :
- mesure d'audience acceptée : un identifiant aléatoire est gardé dans le cookie « cc_vid » (13 mois) ; le même
  visiteur est reconnu d'un jour à l'autre (visiteurs récurrents) ;
- refusée ou pas encore choisie : aucun cookie de mesure ; le visiteur n'est compté que pour la journée, avec une
  empreinte (adresse IP + navigateur + sel qui change chaque jour) dont on ne garde que le hachage.
Aucune adresse IP, aucun identifiant de navigateur ni aucune page visitée n'est enregistré en clair.
Les lignes de plus de 13 mois sont supprimées automatiquement.
"""
import hashlib
import logging
import re
import uuid
from datetime import timedelta

from django.conf import settings
from django.db import IntegrityError, transaction
from django.db.models import Count, F, Q, Sum
from django.utils import timezone

logger = logging.getLogger(__name__)

COOKIE_CONSENTEMENT = "cc_consent"
COOKIE_VISITEUR = "cc_vid"
DUREE_COOKIE_VISITEUR = 395 * 24 * 3600   # 13 mois
DUREE_VISITE = timedelta(minutes=30)
CONSERVATION_JOURS = 395                 # 13 mois

IGNORES = ("/static/", "/media/", "/favicon", "/__reload__/", "/api/", "/admin/", "/monitoring/api/",
           "/i18n/", "/connexion/verifier/", "/jsi18n/")
ROBOTS = re.compile(r"bot|crawl|spider|slurp|curl|wget|python-requests|httpclient|headless|monitor|uptime|preview",
                    re.I)

_derniere_purge = None


def consentement_mesure(request):
    """True si le visiteur a accepté la mesure d'audience dans le bandeau cookies."""
    valeur = request.COOKIES.get(COOKIE_CONSENTEMENT, "")
    return "mesure" in valeur.split(".")[1:]


def _a_compter(request, response):
    if request.method != "GET" or response.status_code != 200:
        return False
    if "text/html" not in (response.get("Content-Type") or ""):
        return False
    if request.headers.get("X-Requested-With") == "XMLHttpRequest" or request.headers.get("HX-Request"):
        return False
    chemin = request.path_info or "/"
    if any(p in chemin for p in IGNORES):
        return False
    agent = request.META.get("HTTP_USER_AGENT", "")
    return bool(agent) and not ROBOTS.search(agent)


def _ip(request):
    # nginx (proxy_params : $proxy_add_x_forwarded_for) AJOUTE la vraie adresse du visiteur en DERNIER ;
    # les valeurs précédentes viennent du navigateur et peuvent être falsifiées.
    transmis = request.META.get("HTTP_X_FORWARDED_FOR", "")
    return (transmis.split(",")[-1].strip() if transmis else request.META.get("REMOTE_ADDR", "")) or ""


def _hacher(*parties):
    return hashlib.sha256(("\0".join([settings.SECRET_KEY, *parties])).encode()).hexdigest()[:40]


def enregistrer_visite(request, response, schema):
    """Appelé par le middleware de monitoring après chaque réponse."""
    if not _a_compter(request, response):
        return
    maintenant = timezone.now()
    jour = timezone.localdate(maintenant)
    consent = consentement_mesure(request)

    if consent:
        vid = request.COOKIES.get(COOKIE_VISITEUR) or ""
        if not re.fullmatch(r"[0-9a-f]{32}", vid):
            vid = uuid.uuid4().hex
            response.set_cookie(COOKIE_VISITEUR, vid, max_age=DUREE_COOKIE_VISITEUR, httponly=True, samesite="Lax",
                                secure=getattr(settings, "SESSION_COOKIE_SECURE", False))
        cle = _hacher("v", vid)
    else:
        if COOKIE_VISITEUR in request.COOKIES:  # consentement retiré : le cookie de mesure est effacé
            response.delete_cookie(COOKIE_VISITEUR, samesite="Lax")
        cle = _hacher("j", jour.isoformat(), _ip(request), request.META.get("HTTP_USER_AGENT", "")[:300])

    authentifie = bool(getattr(getattr(request, "user", None), "is_authenticated", False))
    schema = schema or "public"

    from django_tenants.utils import get_public_schema_name, schema_context
    from .models import VisiteJour
    with schema_context(get_public_schema_name()):
        ligne = (VisiteJour.objects.filter(date=jour, schema_name=schema, cle=cle)
                 .values("id", "derniere").first())
        if ligne:
            nouvelle = ligne["derniere"] < maintenant - DUREE_VISITE
            VisiteJour.objects.filter(pk=ligne["id"]).update(
                pages_vues=F("pages_vues") + 1, visites=F("visites") + (1 if nouvelle else 0),
                derniere=maintenant,
            )
            if authentifie:
                VisiteJour.objects.filter(pk=ligne["id"], authentifie=False).update(authentifie=True)
        else:
            try:
                with transaction.atomic():
                    VisiteJour.objects.create(date=jour, schema_name=schema, cle=cle, consentement=consent,
                                              authentifie=authentifie, pages_vues=1, visites=1,
                                              premiere=maintenant, derniere=maintenant)
            except IntegrityError:  # créée au même instant par un autre worker
                VisiteJour.objects.filter(date=jour, schema_name=schema, cle=cle).update(
                    pages_vues=F("pages_vues") + 1, derniere=maintenant)
        _purger_si_necessaire(jour)


def _purger_si_necessaire(jour):
    global _derniere_purge
    if _derniere_purge == jour:
        return
    _derniere_purge = jour
    from .models import VisiteJour
    VisiteJour.objects.filter(date__lt=jour - timedelta(days=CONSERVATION_JOURS)).delete()


# ------------------------------------------------------------------ statistiques
def _agreger(qs):
    r = qs.aggregate(pages=Sum("pages_vues"), visites=Sum("visites"), visiteurs=Count("cle", distinct=True),
                     consentis=Count("cle", distinct=True, filter=Q(consentement=True)),
                     connectes=Count("cle", distinct=True, filter=Q(authentifie=True)))
    return {k: v or 0 for k, v in r.items()}


def stats_audience(schema=None, jours_graphique=30):
    """
    Compteurs « aujourd'hui », « 7 jours », « 30 jours » et série journalière.
    Visiteurs uniques sur plusieurs jours : exacts pour les visiteurs ayant accepté la mesure d'audience ;
    les autres sont comptés une fois par jour (empreinte quotidienne).
    """
    from django_tenants.utils import get_public_schema_name, schema_context
    from .models import VisiteJour
    aujourd_hui = timezone.localdate()
    with schema_context(get_public_schema_name()):
        base = VisiteJour.objects.all()
        if schema:
            base = base.filter(schema_name=schema)
        res = {
            "aujourd_hui": _agreger(base.filter(date=aujourd_hui)),
            "j7": _agreger(base.filter(date__gt=aujourd_hui - timedelta(days=7))),
            "j30": _agreger(base.filter(date__gt=aujourd_hui - timedelta(days=30))),
        }
        debut = aujourd_hui - timedelta(days=jours_graphique - 1)
        par_jour = {l["date"]: l for l in base.filter(date__gte=debut).values("date").annotate(
            pages=Sum("pages_vues"), visites=Sum("visites"), visiteurs=Count("cle", distinct=True))}
        par_tenant = {l["schema_name"]: l for l in base.filter(date__gt=aujourd_hui - timedelta(days=30))
                      .values("schema_name").annotate(visites=Sum("visites"), visiteurs=Count("cle", distinct=True),
                                                      pages=Sum("pages_vues"))}
    jours = [debut + timedelta(days=i) for i in range(jours_graphique)]
    res["serie"] = {
        "labels": [j.strftime("%d/%m") for j in jours],
        "visites": [(par_jour.get(j) or {}).get("visites") or 0 for j in jours],
        "visiteurs": [(par_jour.get(j) or {}).get("visiteurs") or 0 for j in jours],
        "pages": [(par_jour.get(j) or {}).get("pages") or 0 for j in jours],
    }
    res["par_tenant"] = par_tenant
    j30 = res["j30"]
    res["taux_consentement"] = round(100 * j30["consentis"] / j30["visiteurs"], 1) if j30["visiteurs"] else None
    return res
