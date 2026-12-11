"""Rappels des licences du logiciel web (e-mails J-30, J-7, J-1, grâce, lecture seule).
À lancer une fois par jour (cron / timer systemd) :

    python manage.py rappels_licences
"""
from django.core.management.base import BaseCommand

from licence.rappels import tache_quotidienne


class Command(BaseCommand):
    help = "Envoie les rappels de licence (échéance, délai de grâce, lecture seule)."

    def handle(self, *args, **options):
        n = tache_quotidienne()
        self.stdout.write(self.style.SUCCESS(f"{n} rappel(s) envoyé(s)."))
