from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0025_locationparticulier"),
    ]

    operations = [
        migrations.AddField(
            model_name="vehicule", name="region_plaque",
            field=models.CharField(blank=True, max_length=3, verbose_name="État / province de la plaque"),
        ),
        migrations.AddField(
            model_name="vehicule", name="comte_plaque",
            field=models.CharField(blank=True, max_length=60, verbose_name="Comté (plaque)"),
        ),
    ]
