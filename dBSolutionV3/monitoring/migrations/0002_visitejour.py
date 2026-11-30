from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("monitoring", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="VisiteJour",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("date", models.DateField(db_index=True, verbose_name="Date")),
                ("schema_name", models.CharField(db_index=True, max_length=63, verbose_name="Schéma")),
                ("cle", models.CharField(max_length=64, verbose_name="Visiteur (empreinte)")),
                ("consentement", models.BooleanField(default=False, verbose_name="Mesure d'audience acceptée")),
                ("authentifie", models.BooleanField(default=False, verbose_name="Utilisateur connecté")),
                ("pages_vues", models.PositiveIntegerField(default=0, verbose_name="Pages vues")),
                ("visites", models.PositiveIntegerField(default=0, verbose_name="Visites")),
                ("premiere", models.DateTimeField(verbose_name="Première page")),
                ("derniere", models.DateTimeField(verbose_name="Dernière page")),
            ],
            options={
                "verbose_name": "Visite (jour)",
                "verbose_name_plural": "Visites (jour)",
                "ordering": ["-date"],
                "constraints": [models.UniqueConstraint(fields=("date", "schema_name", "cle"), name="monitoring_visite_unique")],
            },
        ),
    ]
