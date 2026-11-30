from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0042_compteurs_entretiens"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voitureexemplaire",
            name="kilometres_entretien",
            field=models.PositiveIntegerField(
                choices=[
                    (5000, "5000 km"), (6000, "6000 km"), (7000, "7000 km"), (7500, "7500 km"),
                    (8000, "8000 km"), (9000, "9000 km"), (10000, "10000 km"), (12000, "12000 km"),
                    (12500, "12500 km"), (15000, "15000 km"), (20000, "20000 km"), (25000, "25000 km"),
                    (30000, "30000 km"),
                ],
                default=15000,
                verbose_name="Intervalle d'entretien",
            ),
        ),
    ]
