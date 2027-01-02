from django.db import migrations, models


class Migration(migrations.Migration):
    """Norme de CO2 « EPA » : voitures américaines vendues depuis 2013 (cycle américain)."""

    dependencies = [
        ("voiture_modele", "0020_remove_voituremodele_annee_debut_valide_and_more"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voituremodele",
            name="co2_norme",
            field=models.CharField(
                blank=True, default="", max_length=4, verbose_name="Norme du CO2",
                choices=[("WLTP", "WLTP"), ("NEDC", "NEDC"), ("EPA", "EPA (USA)")],
                help_text="Cycle de mesure de la valeur de CO2 : WLTP (depuis 2018) ou NEDC (avant).",
            ),
        ),
    ]
