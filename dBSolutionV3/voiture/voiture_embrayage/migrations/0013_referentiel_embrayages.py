# Référentiel des embrayages : constructeur, désignation, diamètre, intervalle, liens vers les boîtes.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('voiture_embrayage', '0012_alter_voitureembrayage_fabricant'),
        ('voiture_boite', '0006_alter_voitureboite_qualite_huile'),
    ]

    operations = [
        migrations.AddField(
            model_name='voitureembrayage',
            name='boites',
            field=models.ManyToManyField(blank=True, related_name='embrayages', to='voiture_boite.voitureboite',
                                         verbose_name='Boîtes de vitesses'),
        ),
        migrations.AddField(
            model_name='voitureembrayage',
            name='constructeur',
            field=models.CharField(blank=True, help_text='Marque du véhicule (ex. Volkswagen)', max_length=30,
                                   null=True, verbose_name='Constructeur'),
        ),
        migrations.AddField(
            model_name='voitureembrayage',
            name='nom_du_type',
            field=models.CharField(blank=True, max_length=150, null=True, verbose_name='Type / désignation'),
        ),
        migrations.AddField(
            model_name='voitureembrayage',
            name='diametre_mm',
            field=models.PositiveSmallIntegerField(blank=True, null=True, verbose_name='Diamètre du disque (mm)'),
        ),
        migrations.AddField(
            model_name='voitureembrayage',
            name='intervalle_remplacement_km',
            field=models.PositiveIntegerField(blank=True, null=True, verbose_name='Intervalle de remplacement (km)'),
        ),
    ]
