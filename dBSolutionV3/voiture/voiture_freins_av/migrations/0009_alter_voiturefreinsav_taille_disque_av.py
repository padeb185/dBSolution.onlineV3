from django.db import migrations, models


class Migration(migrations.Migration):
    """Libellé : « Taille disque AV » devient « Diamètre disque AV » (aucun changement en base)."""

    dependencies = [
        ("voiture_freins_av", "0008_alter_voiturefreinsav_plaquette_av_matiere"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voiturefreinsav",
            name="taille_disque_av",
            field=models.FloatField(blank=True, null=True, verbose_name="Diamètre disque AV (mm)"),
        ),
    ]
