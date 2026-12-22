from django.db import migrations, models


class Migration(migrations.Migration):
    """Taux de CO2 (g/km, WLTP) de la variante : calcul des taxes du simulateur d'achat."""

    dependencies = [
        ("voiture_modele", "0017_voituremodele_poids_kg"),
    ]

    operations = [
        migrations.AddField(
            model_name="voituremodele",
            name="co2_g_km",
            field=models.PositiveSmallIntegerField(
                blank=True, null=True, verbose_name="Émissions CO2 (g/km, WLTP)",
                help_text="Taux de CO2 de la variante ; sert au calcul des taxes (simulateur d'achat).",
            ),
        ),
    ]
