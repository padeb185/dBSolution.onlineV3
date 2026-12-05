import uuid
import datetime
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
from django.db import migrations, models

import particulier.models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0029_vehicule_courroie"),
    ]

    operations = [
        migrations.AddField(
            model_name="locationparticulier", name="caution_recue_le",
            field=models.DateField(blank=True, null=True, verbose_name="Caution reçue le"),
        ),
        migrations.AddField(
            model_name="locationparticulier", name="caution_rendue_le",
            field=models.DateField(blank=True, null=True, verbose_name="Caution rendue le",
                                   help_text="Date de la restitution (ou de l'encaissement total)."),
        ),
        migrations.AddField(
            model_name="locationparticulier", name="caution_mode_restitution",
            field=models.CharField(choices=[("virement", "Virement"), ("especes", "Espèces")], default="virement",
                                   max_length=10, verbose_name="Caution rendue par"),
        ),
        migrations.AddField(
            model_name="locationparticulier", name="retenue_motif",
            field=models.TextField(blank=True, verbose_name="Motif de la retenue"),
        ),
        migrations.CreateModel(
            name="DommageLocationParticulier",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("date_constat", models.DateField(default=datetime.date.today, verbose_name="Constaté le")),
                ("categorie", models.CharField(choices=[("carrosserie", "Carrosserie"), ("mecanique", "Mécanique / moteur / boîte"),
                                                        ("pneus_jantes", "Pneus et jantes"), ("interieur", "Intérieur"),
                                                        ("vitrage", "Vitrage / éclairage"),
                                                        ("immobilisation", "Immobilisation du véhicule"), ("autre", "Autre")],
                                               default="carrosserie", max_length=15, verbose_name="Catégorie")),
                ("description", models.CharField(max_length=255, verbose_name="Description")),
                ("montant_pieces", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10,
                                                       validators=[django.core.validators.MinValueValidator(0)],
                                                       verbose_name="Pièces")),
                ("montant_main_oeuvre", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10,
                                                            validators=[django.core.validators.MinValueValidator(0)],
                                                            verbose_name="Main-d'œuvre")),
                ("reference_devis", models.CharField(blank=True, max_length=100, verbose_name="Devis / facture de réparation")),
                ("photo", models.ImageField(blank=True, null=True, upload_to=particulier.models.chemin_dommage, verbose_name="Photo")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("location", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="dommages",
                                               to="particulier.locationparticulier")),
            ],
            options={"verbose_name": "Dommage de location", "verbose_name_plural": "Dommages de location",
                     "ordering": ["date_constat", "created_at"]},
        ),
    ]
