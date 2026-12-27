from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_moteur", "0012_wankel"),
    ]

    operations = [
        migrations.RemoveConstraint(model_name="tolerancemoteur", name="tolerance_moteur_unique"),
        migrations.AddField(
            model_name="tolerancemoteur",
            name="preparation",
            field=models.CharField(
                choices=[("standard", "Standard (route)"), ("sport", "Sport"), ("rallye", "Rallye"),
                         ("competition", "Compétition (circuit)")],
                default="standard", max_length=12, verbose_name="Préparation / usage",
                help_text="Jeux du moteur standard, sport, rallye ou compétition. Une valeur vide reprend celle du standard."),
        ),
        migrations.AlterModelOptions(
            name="tolerancemoteur",
            options={"ordering": ["motoriste", "code_moteur", "preparation"],
                     "verbose_name": "Tolérances constructeur (métrologie)",
                     "verbose_name_plural": "Tolérances constructeur (métrologie)"},
        ),
        migrations.AddConstraint(
            model_name="tolerancemoteur",
            constraint=models.UniqueConstraint(fields=("motoriste", "code_moteur", "preparation"),
                                               name="tolerance_moteur_unique"),
        ),
    ]
