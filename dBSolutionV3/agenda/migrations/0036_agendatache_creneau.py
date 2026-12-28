from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("agenda", "0035_agendatache_client_vehicule_facultatif"),
    ]

    operations = [
        migrations.AddField(
            model_name="agendatache", name="date_fin",
            field=models.DateField(blank=True, db_index=True, null=True, verbose_name="Jusqu'au (plusieurs jours)",
                                   help_text="Vide : un seul jour."),
        ),
        migrations.AddField(
            model_name="agendatache", name="creneau",
            field=models.CharField(choices=[("JOURNEE", "Toute la journée"), ("HORAIRE", "Créneau horaire")],
                                   default="JOURNEE", max_length=10, verbose_name="Horaire"),
        ),
        migrations.AddField(
            model_name="agendatache", name="heure_debut",
            field=models.TimeField(blank=True, null=True, verbose_name="De"),
        ),
        migrations.AddField(
            model_name="agendatache", name="heure_fin",
            field=models.TimeField(blank=True, null=True, verbose_name="À"),
        ),
    ]
