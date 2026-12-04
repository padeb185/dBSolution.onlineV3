from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0026_plaques_regions"),
    ]

    operations = [
        migrations.AddField(
            model_name="vehicule", name="plaque_personnalisee",
            field=models.BooleanField(default=False, verbose_name="Plaque personnalisée"),
        ),
    ]
