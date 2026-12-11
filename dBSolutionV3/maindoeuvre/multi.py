"""
Mode multi-mécaniciens sur toutes les interventions.

Les ~200 formulaires d'intervention ont un champ « temps » (heures + minutes) qui crée ou met à jour la fiche
MainDoeuvre. Plutôt que de modifier chaque formulaire, le script static/js/multi_mecaniciens.js ajoute sous ce champ
un bloc « Plusieurs mécaniciens » qui envoie des lignes multi_mec-N-* et recalcule le temps total.

- MultiMecaniciensMiddleware lit ces lignes au POST et les met en attente pour la requête (ContextVar) ;
- à l'enregistrement de la fiche MainDoeuvre (ou de l'intervention qui la référence), les intervenants sont remplacés ;
- multi_mec-actif = 0 (case décochée) : les intervenants de la fiche sont supprimés (retour au mécanicien unique).
"""
from contextvars import ContextVar

PREFIXE = "multi_mec"
MAX_LIGNES = 12
_attente = ContextVar("multi_mecaniciens_attente", default=None)


def lire_post(post, societe_id=None):
    """
    Lignes postées → {"actif": bool, "lignes": [{"utilisateur_id", "minutes", "role"}]} ou None (bloc absent).
    Seuls les utilisateurs actifs de la société sont retenus ; une ligne sans temps ou sans mécanicien est ignorée.
    """
    if f"{PREFIXE}-actif" not in post:
        return None
    from .models import RoleIntervenant
    actif = post.get(f"{PREFIXE}-actif") == "1"
    brutes = []
    for i in range(MAX_LIGNES):
        uid = (post.get(f"{PREFIXE}-{i}-utilisateur") or "").strip()
        if not uid:
            continue

        def entier(nom):
            try:
                return max(0, int(post.get(f"{PREFIXE}-{i}-{nom}") or 0))
            except (TypeError, ValueError):
                return 0
        minutes = entier("heures") * 60 + entier("minutes")
        role = post.get(f"{PREFIXE}-{i}-role") or RoleIntervenant.AIDE
        if role not in RoleIntervenant.values:
            role = RoleIntervenant.AIDE
        if minutes > 0:
            brutes.append({"utilisateur_id": uid, "minutes": minutes, "role": role})
    if brutes:
        from utilisateurs.models import Utilisateur
        qs = Utilisateur.objects.filter(pk__in=[b["utilisateur_id"] for b in brutes], is_active=True)
        if societe_id:
            qs = qs.filter(societe_id=societe_id)
        valides = {str(pk) for pk in qs.values_list("pk", flat=True)}
        brutes = [b for b in brutes if b["utilisateur_id"] in valides]
    return {"actif": actif, "lignes": brutes if actif else [], "applique": False}


def appliquer(main_oeuvre, donnees):
    """Remplace les intervenants de la fiche par les lignes postées."""
    from .models import IntervenantMainDoeuvre
    if not main_oeuvre or not main_oeuvre.pk or donnees is None:
        return
    IntervenantMainDoeuvre.objects.filter(main_oeuvre=main_oeuvre).delete()
    lignes = donnees["lignes"] if donnees["actif"] else []
    # Un seul mécanicien : pas besoin du mode multi (fiche classique)
    if len(lignes) >= 2 or (len(lignes) == 1 and str(lignes[0]["utilisateur_id"]) != str(main_oeuvre.utilisateur_id)):
        for n, l in enumerate(lignes):
            IntervenantMainDoeuvre.objects.create(main_oeuvre=main_oeuvre, utilisateur_id=l["utilisateur_id"],
                                                  temps_minutes=l["minutes"], role=l["role"], ordre=n)
    if hasattr(main_oeuvre, "_intervenants_cache"):
        del main_oeuvre._intervenants_cache


def appliquer_attente(main_oeuvre):
    donnees = _attente.get()
    if donnees is None or donnees.get("applique") or main_oeuvre is None:
        return
    donnees["applique"] = True
    appliquer(main_oeuvre, donnees)


class MultiMecaniciensMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        jeton = None
        if request.method == "POST" and f"{PREFIXE}-actif" in request.POST:
            user = getattr(request, "user", None)
            societe_id = getattr(user, "societe_id", None) if user is not None and user.is_authenticated else None
            if user is not None and user.is_authenticated:
                jeton = _attente.set(lire_post(request.POST, societe_id))
        try:
            return self.get_response(request)
        finally:
            if jeton is not None:
                _attente.reset(jeton)


def _apres_sauvegarde_main_oeuvre(sender, instance, **kwargs):
    try:
        appliquer_attente(instance)
    except Exception:
        pass


def connecter_signaux():
    from django.db.models.signals import post_save
    from .models import MainDoeuvre
    post_save.connect(_apres_sauvegarde_main_oeuvre, sender=MainDoeuvre, dispatch_uid="maindoeuvre_multi_mecaniciens")


# ------------------------------------------------------------------
# Page en cours : retrouver la fiche main-d'œuvre (pré-remplissage du bloc en modification)
# ------------------------------------------------------------------
def fiche_depuis_chemin(chemin, societe_id=None):
    """Fiche MainDoeuvre liée à la page (modification d'une intervention ou d'une fiche main-d'œuvre), ou None."""
    from django.urls import Resolver404, resolve
    from .liaison import modeles_interventions
    from .models import MainDoeuvre
    try:
        match = resolve(chemin)
    except Resolver404:
        return None
    if "main_oeuvre_id" in match.kwargs:
        return MainDoeuvre.objects.filter(pk=match.kwargs["main_oeuvre_id"]).first()
    valeurs = [v for v in match.kwargs.values() if v not in (None, "")]
    if not valeurs:
        return None
    module = getattr(match.func, "__module__", "") or ""
    paquet = module.rsplit(".", 1)[0]
    candidats = [m for m in modeles_interventions() if m.__module__.rsplit(".", 1)[0] == paquet] or []
    for model in candidats:
        for v in valeurs:
            try:
                obj = model._default_manager.filter(pk=v).only("pk", "main_oeuvre").first()
            except Exception:
                continue
            if obj is not None and obj.main_oeuvre_id:
                mo = MainDoeuvre.objects.filter(pk=obj.main_oeuvre_id).first()
                if mo and (not societe_id or not mo.societe_id or mo.societe_id == societe_id):
                    return mo
    return None
