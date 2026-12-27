"""
Crée / met à jour le référentiel des boîtes de vitesses pour un ou plusieurs tenants.

Données :
  - voiture/voiture_boite/data/boites.py      (catalogue saisi : dédoublonné, valeurs normalisées) ;
  - voiture/voiture_boite/data/boites_auto.py (boîtes déduites des véhicules de populate_voitures,
    comme les moteurs des fichiers detail/ : BVM, BVA, DSG, PDK, EDC, EAT, e-CVT, réducteurs…).
Les boîtes sont ensuite liées aux modèles par populate_voitures (liens modèle → boîte).

Exemples :
    python manage.py create_boite_vitesse --all
    python manage.py create_boite_vitesse --tenant carscosts --dry-run
    python manage.py create_boite_vitesse --tenant campus --fabricant ZF
    python manage.py create_boite_vitesse --all --sans-auto      (catalogue saisi uniquement)

Doublons : avant la mise à jour, les boîtes du référentiel de même fabricant et même nom de type (casse et
espaces ignorés) sont fusionnées ; la plus ancienne est gardée et reprend tous les liens (voiture/doublons.py).

Ensuite : python manage.py populate_voitures --all  (pour créer les liens modèle → boîte)
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from maintenance.choices import HuileBoiteEtat
from societe.models import Societe
from voiture.voiture_boite.data.boites import BOITES
from voiture.voiture_boite.data.boites_auto import BOITES_AUTO
from voiture.voiture_boite.models import TypeBoite, VoitureBoite
from voiture.progression import Progression

SPECS = ["type_de_boite", "nombre_rapport", "qualite_huile", "quantite_huile_l", "intervalle_entretien_km", "remarques"]
CHOIX = {
    "type_de_boite": set(TypeBoite.values),
    "qualite_huile": set(HuileBoiteEtat.values),
}


class _DryRun(Exception):
    pass


class Command(BaseCommand):
    help = "Crée ou met à jour les boîtes de vitesses du référentiel pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--fabricant", action="append", dest="fabricants", default=[])
        parser.add_argument("--sans-auto", action="store_true",
                            help="Ne pas créer les boîtes déduites des véhicules (boites_auto.py)")
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args, **opts):
        if opts["all"]:
            tenants = list(Societe.objects.exclude(schema_name=get_public_schema_name()))
        elif opts["tenants"]:
            tenants = list(Societe.objects.filter(schema_name__in=opts["tenants"]))
            manquants = set(opts["tenants"]) - {t.schema_name for t in tenants}
            if manquants:
                raise CommandError(f"Tenant(s) introuvable(s) : {', '.join(sorted(manquants))}")
        else:
            raise CommandError("Préciser --tenant <schema> ou --all")

        filtre = {f.casefold() for f in opts["fabricants"]}
        donnees = _fusion(BOITES, {} if opts["sans_auto"] else BOITES_AUTO)
        donnees = {f: L for f, L in donnees.items() if not filtre or f.casefold() in filtre}
        total = sum(len(L) for L in donnees.values())

        for tenant in tenants:
            st = {"crees": 0, "maj": 0, "doublons": 0}
            with tenant_context(tenant):
                barre = Progression(total, f"[{tenant.schema_name}] boîtes")
                try:
                    with transaction.atomic():
                        from voiture.doublons import normaliser, supprimer_doublons
                        st["doublons"] = supprimer_doublons(
                            VoitureBoite.objects.filter(voitures_exemplaires__isnull=True).distinct(),
                            lambda b: normaliser(b.fabricant, b.nom_du_type))
                        self._peupler(donnees, st, barre)
                        barre.terminer()
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] boîtes de vitesses +{st['crees']} | maj {st['maj']} | doublons supprimés {st['doublons']}"
            ))

    def _peupler(self, donnees, st, barre=None):
        for fabricant, liste in donnees.items():
            for d in liste:
                specs = {k: d.get(k) for k in SPECS}
                specs["remarques"] = specs["remarques"] or None
                for champ, valides in CHOIX.items():
                    if specs[champ] not in valides:
                        specs[champ] = "CONSTRUCTEUR" if champ == "qualite_huile" else TypeBoite.AUTOMATIQUE
                # Boîte du référentiel = boîte non liée à un exemplaire
                catalogue = (VoitureBoite.objects
                             .filter(fabricant__iexact=fabricant, nom_du_type__iexact=d["nom_du_type"],
                                     voitures_exemplaires__isnull=True)
                             .order_by("date_creation").first())
                if catalogue is None:
                    VoitureBoite.objects.create(fabricant=fabricant, nom_du_type=d["nom_du_type"], numero_boite=1,
                                                **specs)
                    st["crees"] += 1
                else:
                    diff = {k: v for k, v in specs.items() if getattr(catalogue, k) != v and v is not None}
                    # Les remarques saisies par le garage ne sont pas écrasées
                    if catalogue.remarques:
                        diff.pop("remarques", None)
                    if diff:
                        VoitureBoite.objects.filter(pk=catalogue.pk).update(**diff)
                        st["maj"] += 1
                if barre:
                    barre.avancer()


def _fusion(saisi, auto):
    """Catalogue saisi prioritaire ; ajoute les boîtes auto absentes (fabricant / nom insensibles à la casse)."""
    res, cles = {}, {}
    for source in (saisi, auto):
        for fab, liste in source.items():
            cle = cles.setdefault(fab.casefold(), fab)
            cible = res.setdefault(cle, [])
            noms = {b["nom_du_type"].casefold() for b in cible}
            cible.extend(b for b in liste if b["nom_du_type"].casefold() not in noms)
    return res
