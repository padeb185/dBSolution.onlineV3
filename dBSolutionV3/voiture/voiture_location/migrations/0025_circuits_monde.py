from django.db import migrations, models

import voiture.voiture_location.models


class Migration(migrations.Migration):
    """Circuits : liste mondiale (continent – pays), choix calculés à l'exécution (plus de migration par ajout)."""

    dependencies = [
        ("voiture_location", "0024_pit_orientation"),
    ]

    operations = [
        migrations.AlterField(
            model_name="location",
            name="circuit",
            field=models.CharField(blank=True, choices=voiture.voiture_location.models.choix_circuits, max_length=40,
                                   null=True, verbose_name="Circuit"),
        ),
        migrations.AlterField(
            model_name="trackday",
            name="circuit",
            field=models.CharField(choices=voiture.voiture_location.models.choix_circuits, max_length=40,
                                   verbose_name="Circuit"),
        ),
    ]
