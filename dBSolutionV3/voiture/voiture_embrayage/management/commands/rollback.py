"""
Rollback du référentiel embrayages : supprime les embrayages créés par create_embrayage
(embrayages « catalogue » : non liés à un exemplaire, remarques terminées par « Données indicatives »).
Les embrayages saisis ou liés à un véhicule client ne sont jamais supprimés.

    python manage.py rollback --tenant carscosts            (simulation : compte seulement)
    python manage.py rollback --all --confirmer             (suppression)
"""
from django.core.management.base import BaseCommand, CommandError
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_embrayage.models import VoitureEmbrayage


class Command(BaseCommand):
    help = "Supprime les embrayages du référentiel créés par create_embrayage (non liés à un exemplaire)."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--confirmer", action="store_true", help="Effectuer réellement la suppression")

    def handle(self, *args, **opts):
        if opts["all"]:
            tenants = list(Societe.objects.exclude(schema_name=get_public_schema_name()))
        elif opts["tenants"]:
            tenants = list(Societe.objects.filter(schema_name__in=opts["tenants"]))
        else:
            raise CommandError("Préciser --tenant <schema> ou --all")

        for tenant in tenants:
            with tenant_context(tenant):
                qs = VoitureEmbrayage.objects.filter(voitures_exemplaires__isnull=True,
                                                     nom_du_type__isnull=False,
                                                     remarques__endswith="Données indicatives")
                n = qs.count()
                if opts["confirmer"]:
                    qs.delete()
                    self.stdout.write(self.style.SUCCESS(f"[{tenant.schema_name}] {n} embrayages supprimés"))
                else:
                    self.stdout.write(self.style.WARNING(
                        f"[{tenant.schema_name}] {n} embrayages seraient supprimés (ajouter --confirmer)"))
