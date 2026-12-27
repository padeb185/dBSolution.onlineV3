from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("metrologie_moteur", "0007_wankel"),
    ]

    operations = [
        migrations.AddField(
            model_name="metrologiemoteur",
            name="preparation",
            field=models.CharField(
                choices=[("standard", "Standard (route)"), ("sport", "Sport"), ("rallye", "Rallye"),
                         ("competition", "Compétition (circuit)")],
                default="standard", max_length=12, verbose_name="Préparation du moteur",
                help_text="Les tolérances constructeur reprises sont celles de cette préparation (standard pour les "
                          "valeurs non renseignées)."),
        ),
    ]
