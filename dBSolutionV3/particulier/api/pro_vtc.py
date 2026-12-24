"""
API VTC de l'application CarsCosts (espace société) : saisie et consultation des courses depuis le téléphone.
Les rapports, la rentabilité et la fiscalité restent sur le site (dBSolution, espace VTC).

    GET  pro/vtc/           contexte : droits, chauffeur(s), véhicules VTC, plateformes, totaux du mois
    GET  pro/vtc/courses/   relevés de courses (?limite=50, ?chauffeur=<id> pour la direction)
    POST pro/vtc/courses/   nouveau relevé (mêmes règles que le formulaire du site : vtc.forms.ReleveForm)

Droits : module VTC actif ; la direction voit et saisit pour tous les chauffeurs, un chauffeur VTC seulement pour
lui-même (fiche de chauffeur liée à son compte). Les pleins des véhicules VTC passent par pro/pleins/.
"""
from decimal import Decimal

from django.db.models import Sum
from django.utils import timezone
from django.utils.translation import gettext as _
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .pro import EspaceSocieteMixin, _code_pays, _nombre, lecture_seule, module_vtc

ZERO = Decimal("0")


class VtcMixin(EspaceSocieteMixin):
    """Résout les droits VTC une fois dans le schéma de la société : self.admin, self.chauffeur."""

    def initial(self, request, *args, **kwargs):
        super().initial(request, *args, **kwargs)
        from vtc.views import chauffeur_de, est_admin_vtc
        self.admin = est_admin_vtc(request.user)
        self.chauffeur = chauffeur_de(request.user)
        if not module_vtc(self.societe):
            self.permission_denied(request, message=_("Le module VTC n'est pas activé pour cette société."))
        if not self.admin and self.chauffeur is None:
            self.permission_denied(request, message=_("Votre compte n'est lié à aucune fiche de chauffeur VTC."))

    def releves(self):
        from vtc.views import _releves
        qs = _releves(self.societe)
        return qs if self.admin else qs.filter(chauffeur=self.chauffeur)


def _nom(c):
    return f"{c.prenom} {c.nom}".strip()


def _vehicule(v):
    ex = v.voiture_exemplaire
    code = _code_pays(ex)
    return {
        "id": str(v.pk), "exemplaire": str(ex.pk), "immatriculation": ex.immatriculation or "",
        "marque": getattr(ex.voiture_marque, "nom_marque", "") or "",
        "modele": getattr(ex.voiture_modele, "nom_modele", "") or "",
        "variante": getattr(ex.voiture_modele, "nom_variante", "") or "",
        "kilometres": ex.kilometres_chassis or 0, "pays_code": code,
        "region": (ex.etat_us if code == "US" else ex.region_plaque) or "", "comte": ex.comte_us or "",
    }


def _releve(r, admin):
    v = r.vehicule.voiture_exemplaire if r.vehicule_id else None
    d = {
        "id": str(r.pk), "date_debut": r.date_debut.isoformat(), "date_fin": r.date_fin.isoformat() if r.date_fin else None,
        "chauffeur": _nom(r.chauffeur), "chauffeur_id": str(r.chauffeur_id),
        "immatriculation": (v.immatriculation or "") if v else "",
        "plateforme": r.plateforme.nom if r.plateforme_id else "",
        "nb_courses": r.nb_courses, "km": r.km, "montant_brut": _nombre(r.montant_brut), "tva": _nombre(r.tva),
        "commission": _nombre(r.commission), "pourboires": _nombre(r.pourboires), "net": _nombre(r.net),
        "redevance": _nombre(r.redevance), "reference": r.reference or "", "remarques": r.remarques or "",
    }
    if admin:
        d["revenu_societe"] = _nombre(r.revenu_societe)
    return d


def _totaux(qs):
    t = qs.aggregate(nb=Sum("nb_courses"), km=Sum("km"), brut=Sum("montant_brut"), net=Sum("net"))
    return {"releves": qs.count(), "courses": t["nb"] or 0, "km": t["km"] or 0,
            "brut": _nombre(t["brut"] or ZERO), "net": _nombre(t["net"] or ZERO)}


def _plateformes(societe):
    """Choix du formulaire du site, à plat : plateformes de la société, puis plateformes courantes du pays."""
    from vtc.forms import ReleveForm
    choix = []
    for code, libelle in ReleveForm(societe=societe).fields["plateforme"].choices:
        if isinstance(libelle, (list, tuple)):          # groupe : (titre, [(code, nom), …])
            choix += [{"code": str(c), "libelle": str(l), "groupe": str(code)} for c, l in libelle]
    return choix


class ContexteVtcView(VtcMixin, APIView):
    def get(self, request):
        from vtc.models import ChauffeurVTC, VehiculeVTC
        from vtc.synchro import synchroniser_vehicules
        try:
            synchroniser_vehicules(self.societe)
        except Exception:
            pass
        vehicules = (VehiculeVTC.objects.filter(societe=self.societe, actif=True)
                     .select_related("voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele"))
        c = self.chauffeur
        aujourdhui = timezone.localdate()
        du_mois = self.releves().filter(date_debut__year=aujourdhui.year, date_debut__month=aujourdhui.month)
        return Response({
            "admin": self.admin, "lecture_seule": lecture_seule(self.societe),
            "chauffeur": ({"id": str(c.pk), "nom": _nom(c),
                           "vehicule_habituel": str(c.vehicule_habituel_id) if c.vehicule_habituel_id else None}
                          if c else None),
            "chauffeurs": ([{"id": str(x.pk), "nom": _nom(x),
                             "vehicule_habituel": str(x.vehicule_habituel_id) if x.vehicule_habituel_id else None}
                            for x in ChauffeurVTC.objects.filter(societe=self.societe, actif=True)]
                           if self.admin else []),
            "vehicules": [_vehicule(v) for v in vehicules],
            "plateformes": _plateformes(self.societe),
            "mois": {"annee": aujourdhui.year, "mois": aujourdhui.month, **_totaux(du_mois)},
        })


class CoursesVtcView(VtcMixin, APIView):
    def get(self, request):
        qs = self.releves()
        chauffeur = request.query_params.get("chauffeur")
        if chauffeur and self.admin:
            from .pro import _uuid
            qs = qs.filter(chauffeur_id=chauffeur) if _uuid(chauffeur) else qs.none()
        try:
            limite = max(1, min(200, int(request.query_params.get("limite") or 50)))
        except ValueError:
            limite = 50
        return Response({"nombre": qs.count(),
                         "courses": [_releve(r, self.admin) for r in qs.order_by("-date_debut", "-created_at")[:limite]]})

    def post(self, request):
        from vtc.forms import ReleveForm
        if lecture_seule(self.societe):
            return Response({"detail": _("Compte en lecture seule (licence non payée)."), "code": "lecture_seule"},
                            status=status.HTTP_403_FORBIDDEN)
        champs = ("chauffeur", "vehicule", "plateforme", "date_debut", "date_fin", "reference", "nb_courses", "km",
                  "montant_brut", "tva", "commission", "pourboires", "redevance", "remarques")
        donnees = {k: ("" if request.data.get(k) is None else str(request.data.get(k))) for k in champs}
        if not self.admin:                               # un chauffeur ne saisit que pour lui, sans fixer sa redevance
            donnees["chauffeur"] = str(self.chauffeur.pk)
            donnees["redevance"] = ""
        if not donnees["date_debut"]:
            donnees["date_debut"] = timezone.localdate().isoformat()
        if not donnees["nb_courses"]:
            donnees["nb_courses"] = "1"
        if not donnees["vehicule"]:
            from vtc.models import ChauffeurVTC
            from .pro import _uuid
            if not self.admin:
                c = self.chauffeur
            else:
                c = (ChauffeurVTC.objects.filter(societe=self.societe, pk=donnees["chauffeur"]).first()
                     if _uuid(donnees["chauffeur"]) else None)
            if c is not None and c.vehicule_habituel_id:
                donnees["vehicule"] = str(c.vehicule_habituel_id)
        form = ReleveForm(donnees, societe=self.societe)
        if not form.is_valid():
            return Response({champ: [str(e) for e in erreurs] for champ, erreurs in form.errors.items()},
                            status=status.HTTP_400_BAD_REQUEST)
        releve = form.save(commit=False)
        releve.societe = self.societe
        releve.save()
        return Response(_releve(releve, self.admin), status=status.HTTP_201_CREATED)
