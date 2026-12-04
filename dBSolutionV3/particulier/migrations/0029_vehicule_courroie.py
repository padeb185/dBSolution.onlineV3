from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0028_paiement"),
    ]

    operations = [
        migrations.AddField(
            model_name="vehicule",
            name="distribution",
            field=models.CharField(blank=True, max_length=12, verbose_name="Distribution", choices=[
                ("COURROIE", "Courroie"), ("CHAINE", "Chaîne"), ("ENGRENAGES", "Engrenages"), ("AUCUNE", "Aucune")]),
        ),
        migrations.AddField(
            model_name="vehicule",
            name="courroie_km",
            field=models.PositiveIntegerField(blank=True, null=True, verbose_name="Remplacement courroie (km)"),
        ),
        migrations.AddField(
            model_name="vehicule",
            name="courroie_ans",
            field=models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Remplacement courroie (années)"),
        ),
    ]
