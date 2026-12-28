# Police d'assurance d'une remorque : véhicule facultatif, remorque facultative (l'un des deux)
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('assurance_police', '0008_carte_verte_franchise'),
        ('voiture_remorque', '0005_assurance_financementremorque'),
        ('voiture_exemplaire', '0052_alter_voitureexemplaire_type_utilisation'),
    ]

    operations = [
        migrations.AlterField(
            model_name='assurancepolice',
            name='voiture_exemplaire',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT,
                                    related_name='polices_assurance', to='voiture_exemplaire.voitureexemplaire',
                                    verbose_name='Véhicule'),
        ),
        migrations.AddField(
            model_name='assurancepolice',
            name='remorque',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT,
                                    related_name='polices_assurance', to='voiture_remorque.remorque',
                                    verbose_name='Remorque'),
        ),
    ]
