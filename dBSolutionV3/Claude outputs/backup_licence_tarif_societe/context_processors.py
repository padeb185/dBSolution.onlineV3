"""{{ licence_tenant }} : état de la licence de la société (bandeau du gabarit de base)."""
from django.utils.functional import SimpleLazyObject


def licence_tenant(request):
    def charger():
        user = getattr(request, "user", None)
        if user is None or not user.is_authenticated:
            return None
        from dBSolutionV3.middleware.modules_tenant import societe_de
        from .etat import etat_societe
        societe = societe_de(request)
        if societe is None or getattr(societe, "schema_name", "") == "public":
            return None
        try:
            return etat_societe(societe)
        except Exception:
            return None
    return {"licence_tenant": SimpleLazyObject(charger)}
