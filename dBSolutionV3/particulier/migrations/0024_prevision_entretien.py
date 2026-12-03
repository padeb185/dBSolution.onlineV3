from django.db import migrations, models

ESSIEUX = [("avant", "Avant"), ("arriere", "Arrière"), ("les_deux", "Avant et arrière")]
AIDE_GROS = "Filtres à air, habitacle et carburant, bougies… en plus de la vidange."
AIDE_ESSIEU = "Disques et plaquettes remplacés : avant, arrière ou les deux."


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0023_cartes_carburant"),
    ]

    operations = [
        migrations.AddField(
            model_name="entretien", name="gros_entretien",
            field=models.BooleanField(default=False, help_text=AIDE_GROS, verbose_name="Gros entretien (grande révision)"),
        ),
        migrations.AddField(
            model_name="entretien", name="essieu",
            field=models.CharField(blank=True, choices=ESSIEUX, help_text=AIDE_ESSIEU, max_length=8,
                                   verbose_name="Essieu (freins)"),
        ),
        migrations.AddField(
            model_name="maintenanceparticulier", name="gros_entretien",
            field=models.BooleanField(default=False, help_text=AIDE_GROS, verbose_name="Gros entretien (grande révision)"),
        ),
        migrations.AddField(
            model_name="maintenanceparticulier", name="essieu",
            field=models.CharField(blank=True, choices=ESSIEUX, help_text=AIDE_ESSIEU, max_length=8,
                                   verbose_name="Essieu (freins)"),
        ),
    ]
