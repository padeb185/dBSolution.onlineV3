# Fixation sur le moyeu : nombre de trous, entraxe (PCD) et alésage du moyeu.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_freins_av", "0010_freins_av_modeles_type"),
    ]

    operations = [
        migrations.AddField(
            model_name="voiturefreinsav", name="nombre_trous",
            field=models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Nombre de trous de fixation",
                help_text="Nombre de vis ou goujons de roue (ex : 5 pour un perçage 5 × 120)."),
        ),
        migrations.AddField(
            model_name="voiturefreinsav", name="entraxe",
            field=models.FloatField(blank=True, null=True, verbose_name="Entraxe des trous (mm)",
                help_text="Diamètre du cercle passant par les trous (PCD), ex : 120 pour un perçage 5 × 120."),
        ),
        migrations.AddField(
            model_name="voiturefreinsav", name="alesage",
            field=models.FloatField(blank=True, null=True, verbose_name="Alésage du moyeu (mm)",
                help_text="Diamètre de centrage du moyeu, ex : 72,6 mm."),
        ),
    ]
