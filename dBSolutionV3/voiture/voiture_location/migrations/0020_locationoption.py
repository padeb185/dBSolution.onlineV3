import django.core.validators
import django.db.models.deletion
from decimal import Decimal

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_location", "0019_caution_dommages"),
    ]

    operations = [
        migrations.CreateModel(
            name="LocationOption",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("type_option", models.CharField(choices=[("camera", "Caméra embarquée"), ("video_vbox", "Video VBOX (vidéo + données)"), ("chrono", "Boîtier chrono"), ("casque_radio", "Casque avec radio"), ("autre", "Autre option")], default="camera", max_length=20, verbose_name="Option")),
                ("modele", models.CharField(blank=True, default="", max_length=100, verbose_name="Modèle")),
                ("numero_appareil", models.CharField(blank=True, default="", help_text="Numéro de série ou repère interne du matériel prêté.", max_length=60, verbose_name="N° de l'appareil")),
                ("quantite", models.PositiveSmallIntegerField(default=1, validators=[django.core.validators.MinValueValidator(1)], verbose_name="Quantité")),
                ("prix_unitaire", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0"))], verbose_name="Prix unitaire TVAC (€)")),
                ("rendu", models.BooleanField(default=False, verbose_name="Matériel rendu")),
                ("remarque", models.CharField(blank=True, default="", max_length=255, verbose_name="Remarque")),
                ("location", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="options", to="voiture_location.location", verbose_name="Location")),
            ],
            options={
                "verbose_name": "Option matériel",
                "verbose_name_plural": "Options matériel",
                "ordering": ["type_option", "id"],
            },
        ),
    ]
