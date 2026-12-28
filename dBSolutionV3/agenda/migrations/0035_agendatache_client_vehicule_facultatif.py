import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("agenda", "0034_alter_agendatache_type_maintenance"),
        ("client_particulier", "__first__"),
    ]

    operations = [
        migrations.AlterField(
            model_name="agendatache",
            name="voiture_exemplaire",
            field=models.ForeignKey(
                blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="agenda_taches",
                to="voiture_exemplaire.voitureexemplaire", verbose_name="Véhicule",
                help_text="Peut être renseigné plus tard (rendez-vous pris pour un client dont le véhicule n'est pas encore encodé)."),
        ),
        migrations.AddField(
            model_name="agendatache",
            name="client",
            field=models.ForeignKey(
                blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="agenda_taches",
                to="client_particulier.clientparticulier", verbose_name="Client"),
        ),
    ]
