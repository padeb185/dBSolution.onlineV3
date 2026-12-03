from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0045_plaques_canada_mexique_monaco"),
    ]

    operations = [
        migrations.AddField(
            model_name="voitureexemplaire", name="intervalle_gros_entretien",
            field=models.PositiveIntegerField(blank=True, null=True, help_text="Vide : deux fois l'intervalle d'entretien.",
                                              verbose_name="Intervalle du gros entretien (km)"),
        ),
        migrations.AddField(
            model_name="voitureexemplaire", name="intervalle_freins_avant",
            field=models.PositiveIntegerField(default=60000, verbose_name="Disques et plaquettes avant (km)"),
        ),
        migrations.AddField(
            model_name="voitureexemplaire", name="intervalle_freins_arriere",
            field=models.PositiveIntegerField(default=80000, verbose_name="Disques et plaquettes arrière (km)"),
        ),
    ]
