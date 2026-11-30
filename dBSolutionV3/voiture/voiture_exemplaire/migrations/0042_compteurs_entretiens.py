from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0041_alter_voitureexemplaire_kilometres_rodage"),
    ]

    operations = [
        migrations.AddField(
            model_name="voitureexemplaire",
            name="nb_entretiens",
            field=models.PositiveIntegerField(default=0, editable=False, verbose_name="Nombre d'entretiens"),
        ),
        migrations.AddField(
            model_name="voitureexemplaire",
            name="nb_petits_entretiens",
            field=models.PositiveIntegerField(default=0, editable=False, verbose_name="Nombre de petits entretiens"),
        ),
        migrations.AddField(
            model_name="voitureexemplaire",
            name="nb_grands_entretiens",
            field=models.PositiveIntegerField(default=0, editable=False, verbose_name="Nombre de grands entretiens"),
        ),
    ]
