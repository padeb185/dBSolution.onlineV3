from django.db import migrations, models


class Migration(migrations.Migration):
    """Couples de serrage constructeur (par motoriste + code moteur) : Nm ou autre unité, serrage angulaire, étapes."""

    dependencies = [
        ("voiture_moteur", "0013_tolerance_preparation"),
    ]

    operations = [
        migrations.CreateModel(
            name="CoupleSerrage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("motoriste", models.CharField(max_length=40, verbose_name="Constructeur (motoriste)")),
                ("code_moteur", models.CharField(max_length=50, verbose_name="Code moteur")),
                ("organe", models.CharField(choices=[("VILEBREQUIN", "Paliers de vilebrequin (chapeaux)"), ("BIELLES", "Chapeaux de bielles"), ("CULASSE", "Culasse (vis de culasse)"), ("ARBRES_CAMES", "Chapeaux d'arbres à cames"), ("CACHE_SOUPAPES", "Cache-soupapes (couvre-culasse)"), ("CARTER_HUILE", "Carter d'huile"), ("BOUGIES", "Bougies"), ("POULIES_AAC", "Poulies / pignons d'arbres à cames"), ("GALET_TENDEUR", "Galet tendeur"), ("GALET_ENROULEUR", "Galet enrouleur"), ("POULIE_DAMPER", "Poulie damper (vilebrequin)"), ("TENDEUR_CHAINE", "Tendeur de chaîne"), ("GUIDES_CHAINE", "Guides de chaîne"), ("AUTRE", "Autre")], max_length=20, verbose_name="Organe")),
                ("precision", models.CharField(blank=True, help_text="Ex. : vis M10, côté distribution, vis neuves…", max_length=80, verbose_name="Précision")),
                ("etape", models.PositiveSmallIntegerField(default=1, verbose_name="Étape")),
                ("couple", models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name="Couple")),
                ("unite", models.CharField(choices=[("NM", "Nm"), ("DANM", "daN·m"), ("KGFM", "kgf·m"), ("LBFFT", "lbf·ft (ft-lb)"), ("LBFIN", "lbf·in (in-lb)")], default="NM", max_length=6, verbose_name="Unité")),
                ("angle_degres", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Serrage angulaire (°)")),
                ("remarque", models.CharField(blank=True, help_text="Ex. : ordre de serrage en spirale, vis à remplacer, filets huilés…", max_length=200, verbose_name="Remarque")),
                ("source", models.CharField(blank=True, max_length=120, verbose_name="Source")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
            ],
            options={"verbose_name": "Couple de serrage", "verbose_name_plural": "Couples de serrage",
                     "ordering": ["motoriste", "code_moteur", "organe", "precision", "etape"]},
        ),
    ]
