from decimal import Decimal

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("geometrie_course", "0002_pays_defaut_tenant"),
    ]

    operations = [
        migrations.AddField(
            model_name="geometriecourse", name="cross_diagonale",
            field=models.CharField(choices=[("AVG_ARD", "AVG + ARD (cross classique)"), ("AVD_ARG", "AVD + ARG (wedge circuit ovale)")],
                                   default="AVG_ARD", max_length=8, verbose_name="Diagonale du cross"),
        ),
        migrations.AddField(
            model_name="geometriecourse", name="cross_cible",
            field=models.DecimalField(blank=True, decimal_places=1, default=Decimal("50.0"), max_digits=4, null=True,
                                      help_text="50 % : voiture équilibrée en virage à gauche comme à droite.",
                                      verbose_name="Cross cible (%)"),
        ),
        migrations.AddField(
            model_name="geometriecourse", name="rapport_levier_av",
            field=models.DecimalField(blank=True, decimal_places=3, max_digits=4, null=True,
                                      help_text="Débattement du ressort / débattement de la roue ; 1 si le ressort agit directement sur la roue.",
                                      verbose_name="Rapport de levier AV"),
        ),
        migrations.AddField(
            model_name="geometriecourse", name="rapport_levier_ar",
            field=models.DecimalField(blank=True, decimal_places=3, max_digits=4, null=True,
                                      help_text="Débattement du ressort / débattement de la roue ; 1 si le ressort agit directement sur la roue.",
                                      verbose_name="Rapport de levier AR"),
        ),
        migrations.CreateModel(
            name="EtapeGeometrieCourse",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("ordre", models.PositiveSmallIntegerField(default=1, verbose_name="Ordre")),
                ("libelle", models.CharField(blank=True, max_length=120, verbose_name="Libellé de l'étape",
                                             help_text="Ex. : réglage des hauteurs, correction du cross, pesée de contrôle…")),
                ("poids_avg", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Poids AVG (kg)")),
                ("poids_avd", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Poids AVD (kg)")),
                ("poids_arg", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Poids ARG (kg)")),
                ("poids_ard", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Poids ARD (kg)")),
                ("pesee_avec_pilote", models.BooleanField(default=True, verbose_name="Pesée avec pilote (ou lest équivalent)")),
                ("poids_pilote", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, help_text="Vide : celui de la fiche.", verbose_name="Poids du pilote équipé (kg)")),
                ("carburant_litres", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name="Carburant à bord (L)")),
                ("hauteur_avg", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Hauteur AVG (mm)")),
                ("hauteur_avd", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Hauteur AVD (mm)")),
                ("hauteur_arg", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Hauteur ARG (mm)")),
                ("hauteur_ard", models.DecimalField(blank=True, decimal_places=1, max_digits=6, null=True, verbose_name="Hauteur ARD (mm)")),
                ("carrossage_avg", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Carrossage AVG (°)")),
                ("carrossage_avd", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Carrossage AVD (°)")),
                ("carrossage_arg", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Carrossage ARG (°)")),
                ("carrossage_ard", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Carrossage ARD (°)")),
                ("chasse_avg", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Chasse AVG (°)")),
                ("chasse_avd", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Chasse AVD (°)")),
                ("pincement_avg", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Pincement AVG")),
                ("pincement_avd", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Pincement AVD")),
                ("pincement_arg", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Pincement ARG")),
                ("pincement_ard", models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name="Pincement ARD")),
                ("precharge_avg", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name="Précharge AVG (mm)")),
                ("precharge_avd", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name="Précharge AVD (mm)")),
                ("precharge_arg", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name="Précharge ARG (mm)")),
                ("precharge_ard", models.DecimalField(blank=True, decimal_places=1, max_digits=5, null=True, verbose_name="Précharge ARD (mm)")),
                ("compression_clics_avg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression AVG (clics)")),
                ("compression_clics_avd", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression AVD (clics)")),
                ("compression_clics_arg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression ARG (clics)")),
                ("compression_clics_ard", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression ARD (clics)")),
                ("compression_hv_clics_avg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression haute vitesse AVG (clics)")),
                ("compression_hv_clics_avd", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression haute vitesse AVD (clics)")),
                ("compression_hv_clics_arg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression haute vitesse ARG (clics)")),
                ("compression_hv_clics_ard", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Compression haute vitesse ARD (clics)")),
                ("detente_clics_avg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Détente AVG (clics)")),
                ("detente_clics_avd", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Détente AVD (clics)")),
                ("detente_clics_arg", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Détente ARG (clics)")),
                ("detente_clics_ard", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Détente ARD (clics)")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("geometrie", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="etapes",
                                                to="geometrie_course.geometriecourse", verbose_name="Géométrie course")),
            ],
            options={"verbose_name": "Étape de réglage / pesée", "verbose_name_plural": "Étapes de réglage / pesée",
                     "ordering": ["ordre", "id"]},
        ),
    ]
