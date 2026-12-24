"""
API « espace société » de l'application CarsCosts : un utilisateur d'une société (tenant de dBSolution) se connecte
avec son compte habituel et consulte, depuis son téléphone, les véhicules et les pleins de sa société ; il peut
aussi enregistrer un plein.

Même session par appareil que les particuliers (securite.AuthentificationAppareil, sessions enregistrées dans le
schéma « particuliers ») ; les données sont lues dans le schéma de la société de l'utilisateur, jamais dans un autre.
"""
from decimal import ROUND_HALF_UP, Decimal

from django.core.exceptions import ValidationError
from django.db import connection
from django.db.models import Max, Q
from django.utils import timezone
from django.utils.translation import gettext as _
from django_tenants.utils import get_public_schema_name, schema_context
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .. import securite
from ..securite import AuthentificationAppareil
from .base import ROLE_PARTICULIER, LimiteUtilisateur, noter_activite, schema_particuliers

# Rôles sans accès à l'espace société de l'application
ROLES_EXCLUS = (ROLE_PARTICULIER, "instructeur externe")
# Chauffeur VTC : ses courses, et seulement les véhicules VTC de la société (pleins compris) — voir pro_vtc.py
ROLE_CHAUFFEUR_VTC = "chauffeur_vtc"


def est_chauffeur_vtc(user):
    return getattr(user, "role", None) == ROLE_CHAUFFEUR_VTC


def module_vtc(societe):
    """Module VTC activé pour la société (lu sur la société : aucune requête dans le schéma du tenant)."""
    try:
        from societe.modules import ModulesActifs
        return "vtc" in ModulesActifs(societe).codes
    except Exception:
        return False


def est_pro(user):
    if not (user and user.is_authenticated and user.is_active) or getattr(user, "bloque", False):
        return False
    schema = getattr(getattr(user, "societe", None), "schema_name", None)
    return bool(schema) and getattr(user, "role", None) not in ROLES_EXCLUS \
        and schema not in (schema_particuliers(), get_public_schema_name())


def lecture_seule(societe):
    """Licence non payée (délai de grâce dépassé) : consultation seulement, comme sur le site."""
    try:
        from licence.etat import etat_societe
        return bool(etat_societe(societe).lecture_seule)
    except Exception:
        return False


def profil(user):
    societe = user.societe
    return {
        "id": user.pk, "email": user.email, "prenom": user.prenom, "nom": user.nom,
        "espace": "pro", "role": user.role, "role_libelle": str(user.get_role_display()),
        "societe": {"nom": str(getattr(societe, "nom", "") or societe), "schema": societe.schema_name},
        "lecture_seule": lecture_seule(societe),
        # Onglet « Courses » de l'application : module VTC actif (les droits précis sont donnés par pro/vtc/)
        "vtc": {"actif": module_vtc(societe), "chauffeur": est_chauffeur_vtc(user)},
    }


class EstPro(permissions.BasePermission):
    message = "Compte de société requis."

    def has_permission(self, request, view):
        return est_pro(request.user)


class EspaceSocieteMixin:
    """Authentification dans le schéma des sessions, puis traitement dans le schéma de la société du compte."""
    authentication_classes = [AuthentificationAppareil]
    permission_classes = [EstPro]
    throttle_classes = [LimiteUtilisateur]

    def dispatch(self, request, *args, **kwargs):
        with schema_context(schema_particuliers()):     # le schéma précédent est rétabli à la sortie
            return super().dispatch(request, *args, **kwargs)

    def initial(self, request, *args, **kwargs):
        super().initial(request, *args, **kwargs)       # authentification + permission
        noter_activite(request.user)
        self.societe = request.user.societe
        connection.set_tenant(self.societe)

    def vehicules(self):
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        qs = VoitureExemplaire.objects.filter(
            Q(client__societe=self.societe) | Q(client__isnull=True, societe=self.societe))
        if est_chauffeur_vtc(self.request.user):        # chauffeur VTC : véhicules VTC en service seulement
            qs = qs.filter(vtc__societe=self.societe, vtc__actif=True)
        return qs


class MoiProView(EspaceSocieteMixin, APIView):
    def get(self, request):
        return Response(profil(request.user))


class DeconnexionProView(EspaceSocieteMixin, APIView):
    """Déconnecte cet appareil seulement."""

    def post(self, request):
        from ..models import SessionAppareil
        with schema_context(schema_particuliers()):
            if isinstance(request.auth, SessionAppareil):
                securite.revoquer(SessionAppareil.objects.filter(pk=request.auth.pk), "deconnexion")
        return Response(status=status.HTTP_204_NO_CONTENT)


def _nombre(valeur, decimales="0.01"):
    return None if valeur is None else float(Decimal(valeur).quantize(Decimal(decimales), rounding=ROUND_HALF_UP))


def _code_pays(vehicule):
    """Code ISO du pays d'immatriculation (l'exemplaire porte le nom du pays : « Belgique »)."""
    try:
        from vtc.templatetags.vtc_plaques import code_pays_plaque
        return code_pays_plaque(vehicule.pays or "")
    except Exception:
        return ""


def _vehicule(v, dernier_plein=None):
    modele = v.voiture_modele
    marque = v.voiture_marque or getattr(modele, "voiture_marque", None)
    code = _code_pays(v)
    return {
        "id": str(v.pk), "immatriculation": v.immatriculation or "", "pays": v.pays or "",
        "marque": getattr(marque, "nom_marque", "") or "", "modele": getattr(modele, "nom_modele", "") or "",
        "variante": getattr(modele, "nom_variante", "") or "", "annee": v.annee_production,
        "kilometres": v.kilometres_chassis or 0, "reservoir": _nombre(getattr(modele, "taille_reservoir", None)),
        "pays_code": code, "region": (v.etat_us if code == "US" else v.region_plaque) or "",
        "comte": v.comte_us or "", "dernier_plein": dernier_plein.isoformat() if dernier_plein else None,
    }


class VehiculesProView(EspaceSocieteMixin, APIView):
    """GET ?q= : véhicules de la société (immatriculation, marque ou modèle). GET <id>/ : un véhicule et son bilan."""

    def get(self, request, pk=None):
        from fuel.models import Fuel
        qs = self.vehicules().select_related("voiture_marque", "voiture_modele__voiture_marque")
        if pk is not None:
            v = qs.filter(pk=pk).first()
            if v is None:
                return Response({"detail": _("Véhicule introuvable.")}, status=status.HTTP_404_NOT_FOUND)
            pleins = Fuel.objects.filter(societe=self.societe, voiture_exemplaire=v)
            dernier = pleins.aggregate(d=Max("date"))["d"]
            return Response({**_vehicule(v, dernier), "bilan": _bilan(pleins)})
        q = (request.query_params.get("q") or "").strip()
        if q:
            qs = qs.filter(Q(immatriculation__icontains=q) | Q(voiture_marque__nom_marque__icontains=q)
                           | Q(voiture_modele__nom_modele__icontains=q))
        derniers = dict(Fuel.objects.filter(societe=self.societe, voiture_exemplaire__in=qs).order_by()
                        .values_list("voiture_exemplaire")
                        .annotate(d=Max("date")).values_list("voiture_exemplaire", "d"))
        liste = [_vehicule(v, derniers.get(v.pk))
                 for v in qs.order_by("voiture_marque__nom_marque", "voiture_modele__nom_modele", "immatriculation")]
        return Response({"societe": profil(request.user)["societe"], "nombre": len(liste), "vehicules": liste})


def _bilan(pleins):
    """Consommation et coût au kilomètre (dernier plein non compté : core.plein_a_plein)."""
    from core.plein_a_plein import bilan, troncons
    from fuel.models import Fuel
    liste, methode = troncons(Fuel.releves_consommation(pleins))
    b = bilan(liste)
    total = pleins.count()
    return {"pleins": total, "km": _nombre(b["km"], "1"), "litres": _nombre(b["quantite"]), "cout": _nombre(b["cout"]),
            "consommation": _nombre(b["conso"]) if b["km"] > 0 else None,
            "cout_km": _nombre(b["cout_km"], "0.001") if b["km"] > 0 else None, "methode": methode}


def _plein(f):
    u = f.utilisateur
    return {
        "id": f.pk, "vehicule": str(f.voiture_exemplaire_id), "immatriculation": f.immatriculation or "",
        "date": timezone.localtime(f.date).isoformat() if f.date else None,
        "type_carburant": f.type_carburant, "type_carburant_libelle": str(f.get_type_carburant_display()),
        "litres": _nombre(f.litres), "prix": _nombre(f.prix_refuelling), "prix_litre": _nombre(f.prix_litre, "0.001"),
        "kilometrage": f.kilometrage_fuel, "variation": f.kilometrage_variation, "station": f.nom_station or "",
        "pays": f.pays, "plein_complet": f.plein_complet, "niveau_restant": f.niveau_restant or "",
        "utilisateur": f"{u.prenom} {u.nom}".strip() if u else "",
    }


class PleinsProView(EspaceSocieteMixin, APIView):
    """GET ?vehicule=<id>&limite=50 : pleins de la société, du plus récent au plus ancien. POST : nouveau plein."""

    def get(self, request):
        from core.pays import pays_societe
        from fuel.models import Fuel, TypeCarburant
        from recharge.models import NiveauReservoir
        qs = Fuel.objects.filter(societe=self.societe).select_related("utilisateur")
        if est_chauffeur_vtc(request.user):
            qs = qs.filter(voiture_exemplaire__in=self.vehicules())
        vehicule = request.query_params.get("vehicule")
        if vehicule:
            v = self.vehicules().filter(pk=vehicule).first() if _uuid(vehicule) else None
            if v is None:
                return Response({"detail": _("Véhicule introuvable.")}, status=status.HTTP_404_NOT_FOUND)
            qs = qs.filter(voiture_exemplaire=v)
        try:
            limite = max(1, min(200, int(request.query_params.get("limite") or 50)))
        except ValueError:
            limite = 50
        return Response({
            "nombre": qs.count(), "pleins": [_plein(f) for f in qs.order_by("-date", "-pk")[:limite]],
            "types_carburant": [{"code": c, "libelle": str(l)} for c, l in TypeCarburant.choices],
            "niveaux": [{"code": c, "libelle": str(l)} for c, l in NiveauReservoir.choices],
            "pays_defaut": pays_societe(self.societe),
        })

    def post(self, request):
        from fuel.services import enregistrer_plein
        if lecture_seule(self.societe):
            return Response({"detail": _("Compte en lecture seule (licence non payée)."), "code": "lecture_seule"},
                            status=status.HTTP_403_FORBIDDEN)
        identifiant = request.data.get("vehicule")
        v = self.vehicules().filter(pk=identifiant).first() if _uuid(identifiant) else None
        if v is None:
            return Response({"vehicule": [_("Véhicule introuvable.")]}, status=status.HTTP_400_BAD_REQUEST)
        try:
            plein = enregistrer_plein(request.user, self.societe, v, request.data)
        except ValidationError as e:
            erreurs = e.message_dict if hasattr(e, "error_dict") else {"detail": e.messages}
            return Response(erreurs, status=status.HTTP_400_BAD_REQUEST)
        return Response(_plein(plein), status=status.HTTP_201_CREATED)


def _uuid(valeur):
    import uuid
    try:
        uuid.UUID(str(valeur))
        return True
    except (ValueError, TypeError, AttributeError):
        return False
