import uuid
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

import voiture.voiture_location.models


class Migration(migrations.Migration):
    """Plan tarifaire : prix TVAC et caution fixe par véhicule, circuit et nombre de tours / kilométrage."""

    dependencies = [
        ("voiture_location", "0025_circuits_monde"),
        ("societe", "0010_alter_societe_numero_tel"),
        ("voiture_exemplaire", "0035_voitureexemplaire_valeur_revente"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="PlanTarifaire",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("circuit", models.CharField(choices=voiture.voiture_location.models.choix_circuits, max_length=40,
                                             verbose_name="Circuit")),
                ("nombre_tours", models.PositiveIntegerField(
                    blank=True, null=True, validators=[django.core.validators.MinValueValidator(1)],
                    help_text="Renseignez le nombre de tours ou le kilométrage (ou les deux).",
                    verbose_name="Nombre de tours")),
                ("kilometrage", models.PositiveIntegerField(
                    blank=True, null=True, validators=[django.core.validators.MinValueValidator(1)],
                    verbose_name="Kilométrage")),
                ("prix", models.DecimalField(decimal_places=2, max_digits=10,
                                             validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                             verbose_name="Prix TVAC (€)")),
                ("caution", models.DecimalField(decimal_places=2, default=Decimal("0"), help_text="0 : pas de caution.",
                                                max_digits=10,
                                                validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                                verbose_name="Caution fixe (€)")),
                ("actif", models.BooleanField(default=True, verbose_name="Actif")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("cree_par", models.ForeignKey(blank=True, editable=False, null=True,
                                               on_delete=django.db.models.deletion.SET_NULL,
                                               related_name="plans_tarifaires_crees", to=settings.AUTH_USER_MODEL)),
                ("societe", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                              related_name="plans_tarifaires", to="societe.societe")),
                ("voiture_exemplaire", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                                         related_name="plans_tarifaires",
                                                         to="voiture_exemplaire.voitureexemplaire",
                                                         verbose_name="Véhicule")),
            ],
            options={
                "verbose_name": "Plan tarifaire",
                "verbose_name_plural": "Plans tarifaires",
                "ordering": ["voiture_exemplaire__immatriculation", "circuit", "nombre_tours", "kilometrage"],
            },
        ),
    ]
