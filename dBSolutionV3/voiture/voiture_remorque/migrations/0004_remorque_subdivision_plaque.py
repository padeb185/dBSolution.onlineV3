from django.db import migrations, models

from voiture.voiture_exemplaire.plaques_usa import ETATS_CHOICES


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_remorque", "0003_alter_remorque_pays"),
    ]

    operations = [
        migrations.AddField(
            model_name="remorque",
            name="etat_us",
            field=models.CharField(blank=True, choices=ETATS_CHOICES, default="", max_length=2, verbose_name="État (USA)"),
        ),
        migrations.AddField(
            model_name="remorque",
            name="comte_us",
            field=models.CharField(blank=True, default="", max_length=60, verbose_name="Comté (USA)"),
        ),
        migrations.AddField(
            model_name="remorque",
            name="region_plaque",
            field=models.CharField(blank=True, default="", max_length=3,
                                   help_text="Canada : province ou territoire ; Mexique : État ; France : département (bande bleue de droite).",
                                   verbose_name="Province / État / département (plaque)"),
        ),
    ]
