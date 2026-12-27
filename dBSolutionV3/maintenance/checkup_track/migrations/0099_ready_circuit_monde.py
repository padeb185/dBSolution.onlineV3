from django.db import migrations, models

import voiture.voiture_location.models


class Migration(migrations.Migration):

    dependencies = [
        ("checkup_track", "0098_alter_checkuptrack_pneu_train_ar_fabricant_and_more"),
    ]

    operations = [
        migrations.AlterField(
            model_name="checkuptrack",
            name="ready_circuit",
            field=models.CharField(blank=True, choices=voiture.voiture_location.models.choix_circuits, default="",
                                   max_length=40, verbose_name="Circuit"),
        ),
    ]
