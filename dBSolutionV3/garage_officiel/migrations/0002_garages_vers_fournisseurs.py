"""Reprend les garages officiels existants dans les fournisseurs (une fiche Fournisseur liée par garage)."""
from django.db import migrations


def reprendre(apps, schema_editor):
    from garage_officiel.fournisseurs import synchroniser
    GarageOfficiel = apps.get_model("garage_officiel", "GarageOfficiel")
    Fournisseur = apps.get_model("fournisseur", "Fournisseur")
    for garage in GarageOfficiel.objects.select_related("adresse").all():
        synchroniser(garage, Fournisseur)


class Migration(migrations.Migration):

    dependencies = [
        ("garage_officiel", "0001_initial"),
        ("fournisseur", "0013_fournisseur_garage_officiel"),
    ]

    operations = [
        migrations.RunPython(reprendre, migrations.RunPython.noop),
    ]
