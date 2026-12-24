# Simulations du simulateur d'achat enregistrées (espace Direction) – 24/12/2026

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("investissements", "0003_commandevehicule"),
        ("societe", "0002_alter_societe_adresse"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="SimulationAchat",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nom", models.CharField(max_length=150, verbose_name="Nom de la simulation")),
                ("vehicule", models.CharField(blank=True, max_length=250, verbose_name="Véhicule")),
                ("parametres", models.JSONField(blank=True, default=dict, verbose_name="Hypothèses")),
                ("prix", models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name="Prix d'achat")),
                ("a_payer_achat", models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name="À payer à l'achat")),
                ("mensualite", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, verbose_name="Mensualité du prêt")),
                ("budget_mensuel", models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name="Budget mensuel")),
                ("valeur_revente", models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name="Valeur de revente espérée")),
                ("cout_mois", models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name="Coût net par mois")),
                ("cout_km", models.DecimalField(decimal_places=3, default=0, max_digits=10, verbose_name="Coût au kilomètre")),
                ("annees", models.PositiveSmallIntegerField(default=0, verbose_name="Durée de détention (années)")),
                ("km_an", models.PositiveIntegerField(default=0, verbose_name="Kilomètres par an")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("cree_par", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="simulations_achat", to=settings.AUTH_USER_MODEL, verbose_name="Créé par")),
                ("societe", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="simulations_achat", to="societe.societe")),
            ],
            options={
                "verbose_name": "Simulation d'achat",
                "verbose_name_plural": "Simulations d'achat",
                "ordering": ["-updated_at"],
            },
        ),
    ]
