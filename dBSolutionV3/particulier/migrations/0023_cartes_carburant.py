import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0022_journalabonnement"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="CarteCarburantParticulier",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nom", models.CharField(max_length=80, verbose_name="Nom de la carte")),
                ("fournisseur", models.CharField(blank=True, help_text="TotalEnergies, Shell, Ionity, employeur…", max_length=80, verbose_name="Émetteur")),
                ("type_carte", models.CharField(choices=[("carburant", "Carburant"), ("recharge", "Recharge électrique"), ("mixte", "Carburant et recharge")], default="carburant", max_length=10, verbose_name="Type")),
                ("numero_fin", models.CharField(blank=True, max_length=4, verbose_name="4 derniers chiffres")),
                ("date_expiration", models.DateField(blank=True, null=True, verbose_name="Date d'expiration")),
                ("plafond_mensuel", models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Plafond mensuel")),
                ("payee_par_employeur", models.BooleanField(default=False, help_text="Carte de la société : les dépenses ne sont pas à votre charge (exclues du coût au km).", verbose_name="Payée par l'employeur")),
                ("actif", models.BooleanField(default=True, verbose_name="Active")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("proprietaire", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="cartes_carburant_particulier", to=settings.AUTH_USER_MODEL)),
                ("vehicule", models.ForeignKey(blank=True, help_text="Vide : carte utilisable pour tous vos véhicules.", null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="cartes_carburant", to="particulier.vehicule", verbose_name="Véhicule attribué")),
            ],
            options={
                "verbose_name": "Carte carburant / recharge",
                "verbose_name_plural": "Cartes carburant / recharge",
                "ordering": ["-actif", "nom"],
            },
        ),
        migrations.AddField(
            model_name="plein",
            name="carte",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="pleins", to="particulier.cartecarburantparticulier", verbose_name="Carte carburant / recharge"),
        ),
    ]
