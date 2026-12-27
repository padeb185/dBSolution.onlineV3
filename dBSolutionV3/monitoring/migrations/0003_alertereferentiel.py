from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("monitoring", "0002_visitejour"),
    ]

    operations = [
        migrations.CreateModel(
            name="AlerteReferentiel",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("cree_le", models.DateTimeField(auto_now_add=True, db_index=True, verbose_name="Date")),
                ("schema_name", models.CharField(db_index=True, max_length=63, verbose_name="Schéma")),
                ("tenant_nom", models.CharField(blank=True, default="", max_length=200, verbose_name="Tenant")),
                ("type", models.CharField(choices=[
                    ("marque", "Marque"), ("modele", "Modèle"), ("generation", "Génération"),
                    ("variante", "Variante"), ("moteur", "Moteur"), ("boite", "Boîte de vitesses"),
                    ("embrayage", "Embrayage"), ("couleur", "Couleur"), ("freins_av", "Freins avant"),
                    ("freins_ar", "Freins arrière"), ("tambours", "Freins à tambour"),
                    ("tolerances", "Tolérances de métrologie (référentiel)"),
                    ("tolerances_metro", "Tolérances saisies dans une métrologie"),
                ], db_index=True, max_length=20, verbose_name="Type")),
                ("action", models.CharField(choices=[("creation", "Création"), ("modification", "Modification")],
                                            default="creation", max_length=15, verbose_name="Action")),
                ("objet", models.CharField(blank=True, default="", max_length=255, verbose_name="Objet")),
                ("objet_id", models.CharField(blank=True, default="", max_length=64, verbose_name="Identifiant de l'objet")),
                ("auteur_email", models.CharField(blank=True, default="", max_length=254, verbose_name="Auteur (e-mail)")),
                ("auteur_nom", models.CharField(blank=True, default="", max_length=200, verbose_name="Auteur")),
                ("details", models.JSONField(blank=True, default=list, verbose_name="Détails")),
                ("lu", models.BooleanField(db_index=True, default=False, verbose_name="Lue")),
                ("lu_le", models.DateTimeField(blank=True, null=True, verbose_name="Lue le")),
                ("lu_par", models.CharField(blank=True, default="", max_length=254, verbose_name="Lue par")),
            ],
            options={
                "verbose_name": "Alerte référentiel",
                "verbose_name_plural": "Alertes référentiel",
                "ordering": ["-cree_le"],
            },
        ),
    ]
