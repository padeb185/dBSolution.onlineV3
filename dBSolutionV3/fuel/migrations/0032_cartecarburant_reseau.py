from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("fuel", "0031_cartecarburant"),
    ]

    operations = [
        migrations.AddField(
            model_name="cartecarburant", name="reseau",
            field=models.CharField(blank=True, max_length=20, verbose_name="Réseau"),
        ),
    ]
