"""
Associe les boîtes de vitesses aux moteurs, d'après les modèles du référentiel (une boîte est liée aux
moteurs des modèles où elle est montée). Ajoute seulement les liens manquants.

Exemples :
    python manage.py lier_boites_moteurs --all
    python manage.py lier_boites_moteurs --tenant carscosts --dry-run

populate_voitures le fait aussi automatiquement après avoir lié les boîtes aux modèles.
"""
from django.core.management.base import BaseCommand, CommandError
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_boite.liens import lier_boites_moteurs


class Command(BaseCommand):
    help = "Lie les boîtes de vitesses aux moteurs d'après les modèles (tous tenants avec --all)."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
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
        for tenant in tenants:
            with tenant_context(tenant):
                n = lier_boites_moteurs(enregistrer=not opts["dry_run"])
            suffixe = " (simulation)" if opts["dry_run"] else ""
            self.stdout.write(self.style.SUCCESS(f"[{tenant.schema_name}] liens boîte ↔ moteur +{n}{suffixe}"))
