from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0046_intervalles_prevision"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voitureexemplaire", name="region_plaque",
            field=models.CharField(
                blank=True, default="", max_length=3, verbose_name="Province / État / département (plaque)",
                help_text="Canada : province ou territoire ; Mexique : État (imprimé en haut de la plaque) ; "
                          "France : département sur la bande bleue de droite."),
        ),
    ]
