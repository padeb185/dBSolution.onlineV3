# Système de freinage : désignation, type (disques / tambours), modèles équipés, étrier et tambours.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_freins_ar", "0009_alter_voiturefreinsar_plaquette_ar_matiere"),
        ("voiture_modele", "0015_voituremodele_unique_generation_phase"),
    ]

    operations = [
        migrations.AddField(
            model_name="voiturefreinsar", name="designation",
            field=models.CharField(blank=True, default="", max_length=120, verbose_name="Désignation",
                                   help_text="Ex : Disques ventilés 312 mm – étrier 2 pistons"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="type_frein",
            field=models.CharField(choices=[("DISQUE", "Disques"), ("TAMBOUR", "Tambours")], default="DISQUE",
                                   max_length=10, verbose_name="Type de frein"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="voitures_modeles",
            field=models.ManyToManyField(blank=True, related_name="freins_ar", to="voiture_modele.voituremodele",
                                         verbose_name="Modèles équipés",
                                         help_text="Constructeur, modèle, génération, phase et variante équipés de ce système."),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="marque_etrier",
            field=models.CharField(blank=True, default="", max_length=100, verbose_name="Marque de l'étrier"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="nombre_pistons",
            field=models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Nombre de pistons de l'étrier"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="diametre_tambour",
            field=models.FloatField(blank=True, null=True, verbose_name="Diamètre du tambour (mm)"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="diametre_max_tambour",
            field=models.FloatField(blank=True, null=True, verbose_name="Diamètre maximum du tambour (mm)"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="epaisseur_garnitures",
            field=models.FloatField(blank=True, null=True, verbose_name="Épaisseur des garnitures (mm)"),
        ),
        migrations.AddField(
            model_name="voiturefreinsar", name="epaisseur_min_garnitures",
            field=models.FloatField(blank=True, null=True, verbose_name="Épaisseur minimum des garnitures (mm)"),
        ),
    ]
