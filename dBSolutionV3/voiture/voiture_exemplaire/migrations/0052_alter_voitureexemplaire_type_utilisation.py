# Type d'utilisation « Revente (véhicule d'occasion) » : bascule le véhicule dans le module occasion – 24/12/2026

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('voiture_exemplaire', '0051_teinte_couleur'),
    ]

    operations = [
        migrations.AlterField(
            model_name='voitureexemplaire',
            name='type_utilisation',
            field=models.CharField(choices=[('societe', 'Société'), ('client', 'Client'), ('prive', 'Privé'), ('location', 'Location'), ('interne', 'Interne'), ('utilitaire', 'Véhicule utilitaire (société)'), ('vtc', 'VTC / taxi'), ('revente', "Revente (véhicule d'occasion)")], default='client', max_length=10),
        ),
    ]
