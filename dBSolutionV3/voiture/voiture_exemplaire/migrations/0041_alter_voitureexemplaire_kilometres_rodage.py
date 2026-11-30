from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0040_financementvehicule"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voitureexemplaire",
            name="kilometres_rodage",
            field=models.PositiveIntegerField(
                choices=[
                    (1, "Fait en usine"), (0, "Pas de rodage"),
                    (1000, "1000 km"), (2000, "2000 km"), (3000, "3000 km"),
                    (4000, "4000 km"), (5000, "5000 km"),
                ],
                default=1000,
                verbose_name="Kilométrage de rodage",
            ),
        ),
    ]
