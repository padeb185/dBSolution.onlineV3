from django.db import migrations, models


class Migration(migrations.Migration):
    """Norme de mesure du CO2 de la variante (WLTP ou NEDC) ; libellé du taux de CO2 sans mention de norme."""

    dependencies = [
        ("voiture_modele", "0018_voituremodele_co2_g_km"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voituremodele",
            name="co2_g_km",
            field=models.PositiveSmallIntegerField(
                blank=True, null=True, verbose_name="Émissions CO2 (g/km)",
                help_text="Taux de CO2 de la variante ; sert au calcul des taxes (simulateur d'achat).",
            ),
        ),
        migrations.AddField(
            model_name="voituremodele",
            name="co2_norme",
            field=models.CharField(
                blank=True, default="", max_length=4, verbose_name="Norme du CO2",
                choices=[("WLTP", "WLTP"), ("NEDC", "NEDC")],
                help_text="Cycle de mesure de la valeur de CO2 : WLTP (depuis 2018) ou NEDC (avant).",
            ),
        ),
    ]
