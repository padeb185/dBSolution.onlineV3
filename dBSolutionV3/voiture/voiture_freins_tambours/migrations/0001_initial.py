import uuid

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("societe", "0013_societe_etat_pays_us"),
        ("voiture_modele", "0015_voituremodele_unique_generation_phase"),
        ("voiture_exemplaire", "0044_plaques_usa"),
    ]

    operations = [
        migrations.CreateModel(
            name="VoitureFreinsTambour",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("designation", models.CharField(blank=True, default="", help_text="Ex : Tambours Ø 228 mm – 4 × 100", max_length=120, verbose_name="Désignation")),
                ("essieu", models.CharField(choices=[("AR", "Arrière"), ("AV", "Avant")], default="AR", max_length=2, verbose_name="Essieu")),
                ("marque_tambour", models.CharField(blank=True, default="", max_length=100, verbose_name="Marque du tambour")),
                ("numero_oem_tambour", models.CharField(blank=True, default="", max_length=25, verbose_name="N° OEM du tambour")),
                ("diametre_tambour", models.FloatField(blank=True, null=True, verbose_name="Diamètre du tambour (mm)")),
                ("diametre_max_tambour", models.FloatField(blank=True, help_text="Cote maximale après usure ou réalésage, gravée dans le tambour.", null=True, verbose_name="Diamètre maximum du tambour (mm)")),
                ("largeur_tambour", models.FloatField(blank=True, null=True, verbose_name="Largeur de la piste de freinage (mm)")),
                ("marque_machoires", models.CharField(blank=True, default="", max_length=100, verbose_name="Marque des mâchoires")),
                ("numero_oem_machoires", models.CharField(blank=True, default="", max_length=25, verbose_name="N° OEM des mâchoires")),
                ("epaisseur_garnitures", models.FloatField(blank=True, null=True, verbose_name="Épaisseur des garnitures (mm)")),
                ("epaisseur_min_garnitures", models.FloatField(blank=True, null=True, verbose_name="Épaisseur minimum des garnitures (mm)")),
                ("nombre_trous", models.PositiveSmallIntegerField(blank=True, help_text="Nombre de vis ou goujons de roue (ex : 4 pour un perçage 4 × 100).", null=True, verbose_name="Nombre de trous de fixation")),
                ("entraxe", models.FloatField(blank=True, help_text="Diamètre du cercle passant par les trous (PCD), ex : 100 pour un perçage 4 × 100.", null=True, verbose_name="Entraxe des trous (mm)")),
                ("alesage", models.FloatField(blank=True, help_text="Diamètre de centrage du moyeu, ex : 57,1 mm.", null=True, verbose_name="Alésage du moyeu (mm)")),
                ("remarques", models.TextField(blank=True, null=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True, null=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, null=True, verbose_name="Mis à jour le")),
                ("societe", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="freins_tambours", to="societe.societe")),
                ("voitures_exemplaires", models.ManyToManyField(blank=True, related_name="freins_tambours", to="voiture_exemplaire.voitureexemplaire")),
                ("voitures_modeles", models.ManyToManyField(blank=True, help_text="Constructeur, modèle, génération, phase et variante équipés de ces tambours.", related_name="freins_tambours", to="voiture_modele.voituremodele", verbose_name="Modèles équipés")),
            ],
            options={
                "verbose_name": "Freins à tambours",
                "verbose_name_plural": "Freins à tambours",
                "ordering": ["essieu", "designation"],
            },
        ),
    ]
