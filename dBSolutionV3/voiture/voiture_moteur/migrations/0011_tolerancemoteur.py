# Tolérances constructeur de métrologie (par constructeur et par moteur) – 10/12/2026

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('voiture_moteur', '0010_moteurvoiture_remplacement_courroie'),
    ]

    operations = [
        migrations.CreateModel(
            name='ToleranceMoteur',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('motoriste', models.CharField(max_length=40, verbose_name='Constructeur (motoriste)')),
                ('code_moteur', models.CharField(blank=True, default='', help_text='Vide : tolérances générales du constructeur, appliquées à tous ses moteurs (complétées par celles du code moteur).', max_length=50, verbose_name='Code moteur')),
                ('source', models.CharField(blank=True, default='', help_text='Ex. manuel de réparation, RTA n°…, Elsa, WIS, métrologie du véhicule…', max_length=120, verbose_name='Source')),
                ('tol_chemise_diametre_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Chemise : diamètre mini')),
                ('tol_chemise_diametre_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Chemise : diamètre maxi (usure)')),
                ('tol_chemise_ovalisation_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Chemise : ovalisation maxi')),
                ('tol_chemise_conicite_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Chemise : conicité maxi')),
                ('tol_jeu_piston_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu piston / chemise mini')),
                ('tol_jeu_piston_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu piston / chemise maxi')),
                ('tol_segment_feu_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Segment de feu : jeu à la coupe mini')),
                ('tol_segment_feu_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Segment de feu : jeu à la coupe maxi')),
                ('tol_segment_etancheite_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name="Segment d'étanchéité : jeu à la coupe mini")),
                ('tol_segment_etancheite_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name="Segment d'étanchéité : jeu à la coupe maxi")),
                ('tol_segment_racleur_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Segment racleur : jeu à la coupe mini')),
                ('tol_segment_racleur_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Segment racleur : jeu à la coupe maxi')),
                ('tol_maneton_diametre_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Maneton : diamètre mini')),
                ('tol_maneton_diametre_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Maneton : diamètre maxi')),
                ('tol_maneton_ovalisation_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Maneton : ovalisation maxi')),
                ('tol_maneton_conicite_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Maneton : conicité maxi')),
                ('tol_tourillon_diametre_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Tourillon : diamètre mini')),
                ('tol_tourillon_diametre_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Tourillon : diamètre maxi')),
                ('tol_tourillon_ovalisation_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Tourillon : ovalisation maxi')),
                ('tol_tourillon_conicite_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Tourillon : conicité maxi')),
                ('tol_jeu_maneton_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu coussinets de bielle / maneton mini')),
                ('tol_jeu_maneton_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu coussinets de bielle / maneton maxi')),
                ('tol_jeu_tourillon_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu coussinets de palier / tourillon mini')),
                ('tol_jeu_tourillon_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu coussinets de palier / tourillon maxi')),
                ('tol_pied_bielle_ovalisation_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Pied de bielle : ovalisation maxi')),
                ('tol_jeu_pied_bielle_min', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu axe / pied de bielle mini')),
                ('tol_jeu_pied_bielle_max', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Jeu axe / pied de bielle maxi')),
                ('volume_chambre_nominal_cm3', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Volume de la chambre de combustion constructeur (cm³)')),
                ('volume_complementaire_cm3', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name='Volume joint de culasse + piston (cm³)')),
                ('remarques', models.TextField(blank=True, default='', verbose_name='Remarques')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Créé le')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Mis à jour le')),
            ],
            options={
                'verbose_name': 'Tolérances constructeur (métrologie)',
                'verbose_name_plural': 'Tolérances constructeur (métrologie)',
                'ordering': ['motoriste', 'code_moteur'],
                'constraints': [models.UniqueConstraint(fields=('motoriste', 'code_moteur'), name='tolerance_moteur_unique')],
            },
        ),
    ]
