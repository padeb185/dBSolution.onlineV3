import uuid
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0030_location_caution_dommages"),
    ]

    operations = [
        migrations.AlterField(
            model_name="vehicule", name="type_vehicule",
            field=models.CharField(choices=[("personnel", "Personnel"), ("utilitaire", "Utilitaire"), ("societe", "Société"),
                                            ("location", "Location"), ("vtc", "VTC / taxi")],
                                   default="personnel", max_length=12, verbose_name="Type de véhicule"),
        ),
        migrations.CreateModel(
            name="RevenuVTC",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("plateforme", models.CharField(choices=[("uber", "Uber"), ("bolt", "Bolt"), ("heetch", "Heetch"),
                                                         ("freenow", "FREENOW"), ("cabify", "Cabify"),
                                                         ("direct", "Clients directs"), ("autre", "Autre plateforme")],
                                                default="uber", max_length=10, verbose_name="Plateforme")),
                ("date_debut", models.DateField(verbose_name="Du")),
                ("date_fin", models.DateField(blank=True, help_text="Vide : une seule journée.", null=True, verbose_name="Au")),
                ("courses", models.PositiveIntegerField(blank=True, null=True, verbose_name="Nombre de courses")),
                ("brut", models.DecimalField(decimal_places=2, default=Decimal("0.00"), help_text="Prix payé par les clients, avant la commission.",
                                             max_digits=10, verbose_name="Montant des courses (brut)")),
                ("commission", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10,
                                                   validators=[django.core.validators.MinValueValidator(0)],
                                                   verbose_name="Commission de la plateforme")),
                ("pourboires", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10,
                                                   validators=[django.core.validators.MinValueValidator(0)],
                                                   verbose_name="Pourboires")),
                ("bonus", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10, verbose_name="Primes et promotions")),
                ("net", models.DecimalField(blank=True, decimal_places=2, help_text="Vide : brut − commission + pourboires + primes.",
                                            max_digits=10, null=True, verbose_name="Montant net versé")),
                ("heures_en_ligne", models.DecimalField(blank=True, decimal_places=2, max_digits=6, null=True,
                                                        validators=[django.core.validators.MinValueValidator(0)],
                                                        verbose_name="Heures en ligne")),
                ("km_en_course", models.PositiveIntegerField(blank=True, null=True, verbose_name="Kilomètres en course")),
                ("source", models.CharField(choices=[("manuel", "Saisie"), ("import", "Import")], default="manuel",
                                            max_length=8, verbose_name="Source")),
                ("reference", models.CharField(blank=True, db_index=True, max_length=80, verbose_name="Référence d'import")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("vehicule", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="revenus_vtc",
                                               to="particulier.vehicule")),
            ],
            options={"verbose_name": "Revenu VTC", "verbose_name_plural": "Revenus VTC",
                     "ordering": ["-date_debut", "plateforme"]},
        ),
    ]
