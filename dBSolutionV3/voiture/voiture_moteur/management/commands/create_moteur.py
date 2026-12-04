"""
Crée / met à jour le référentiel moteurs pour un ou plusieurs tenants.

Données : voiture/voiture_moteur/data/moteurs.py (trié, dédoublonné, valeurs normalisées).

Exemples :
    python manage.py create_moteur --all
    python manage.py create_moteur --tenant carscosts --dry-run
    python manage.py create_moteur --tenant campus --motoriste Porsche

Ensuite : python manage.py populate_voitures --all  (pour créer les liens modèle → moteur)
"""
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_moteur.data.moteurs import MOTEURS
from voiture.voiture_moteur.models import ArchitectureMoteur, MoteurVoiture, TypeCarburant, TypeDistribution, TypeMoteur
from maintenance.choices import HuileEtat
from voiture.progression import Progression

SPECS = ["type_moteur", "carburant", "cylindree_l", "distribution", "nombre_cylindres", "architecture", "puissance_ch",
         "puissance_tr_min", "couple_nm", "couple_tr_min", "qualite_huile", "quantite_huile_l",
         "intervalle_km_entretien"]
CHOIX = {
    "type_moteur": set(TypeMoteur.values),
    "carburant": set(TypeCarburant.values),
    "distribution": set(TypeDistribution.values),
    "architecture": set(ArchitectureMoteur.values),   # vide sur un moteur d'exemplaire → valeur du référentiel
    "qualite_huile": set(HuileEtat.values) | {"10W30"},
}


class _DryRun(Exception):
    pass


class Command(BaseCommand):
    help = "Crée ou met à jour les moteurs du référentiel pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--motoriste", action="append", dest="motoristes", default=[])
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

        filtre = {m.casefold() for m in opts["motoristes"]}
        donnees = {m: L for m, L in MOTEURS.items() if not filtre or m.casefold() in filtre}

        total = sum(len(L) for L in donnees.values())
        for tenant in tenants:
            st = {"crees": 0, "maj": 0, "corriges": 0}
            with tenant_context(tenant):
                barre = Progression(total, f"[{tenant.schema_name}] moteurs")
                try:
                    with transaction.atomic():
                        self._peupler(donnees, st, barre)
                        barre.terminer()
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] moteurs +{st['crees']} | maj {st['maj']} | "
                f"valeurs invalides corrigées sur moteurs d'exemplaires {st['corriges']}"
            ))

    def _peupler(self, donnees, st, barre=None):
        for motoriste, liste in donnees.items():
            for d in liste:
                specs = {k: d[k] for k in SPECS}
                # Cotes facultatives des données : alésage, course (mm), taux de compression
                for k in ("alesage_mm", "course_mm", "taux_compression"):
                    if d.get(k) is not None:
                        specs[k] = Decimal(str(d[k]))
                if specs.get("alesage_mm") is None:
                    from voiture.voiture_moteur.data.cotes import cotes_pour
                    r = cotes_pour(motoriste, d["code_moteur"], d.get("cylindree_l"), d.get("nombre_cylindres"),
                                   d.get("carburant"))
                    if r:
                        specs["alesage_mm"], specs["course_mm"] = Decimal(str(r[0])), Decimal(str(r[1]))
                # Courroie de distribution : préconisation constructeur (données, sinon règles du référentiel)
                from voiture.voiture_moteur.data.courroies import remplacement_courroie
                km_c, ans_c = (d.get("remplacement_courroie_km"), d.get("remplacement_courroie_ans")) \
                    if (d.get("remplacement_courroie_km") or d.get("remplacement_courroie_ans")) \
                    else remplacement_courroie(motoriste, d["code_moteur"], d.get("distribution"))
                if d.get("distribution") != "COURROIE":
                    km_c = ans_c = None
                specs["remplacement_courroie_km"], specs["remplacement_courroie_ans"] = km_c, ans_c
                if specs["quantite_huile_l"] is not None:
                    specs["quantite_huile_l"] = Decimal(str(specs["quantite_huile_l"])).quantize(Decimal("0.01"))
                tous = MoteurVoiture.objects.filter(motoriste__iexact=motoriste, code_moteur__iexact=d["code_moteur"])
                catalogue = tous.filter(voitures_exemplaires__isnull=True).order_by("date_creation").first()

                if catalogue is None:
                    # bulk_create : contourne save() qui recopierait les specs d'un moteur d'exemplaire existant
                    MoteurVoiture.objects.bulk_create([MoteurVoiture(motoriste=motoriste, code_moteur=d["code_moteur"], **specs)])
                    st["crees"] += 1
                else:
                    diff = {k: v for k, v in specs.items() if getattr(catalogue, k) != v}
                    if diff:
                        MoteurVoiture.objects.filter(pk=catalogue.pk).update(**diff)
                        st["maj"] += 1

                # moteurs liés à des exemplaires : on ne corrige que les valeurs hors choix
                for champ, valides in CHOIX.items():
                    n = tous.exclude(**{f"{champ}__in": valides}).update(**{champ: specs[champ]})
                    st["corriges"] += n
                if barre:
                    barre.avancer()
