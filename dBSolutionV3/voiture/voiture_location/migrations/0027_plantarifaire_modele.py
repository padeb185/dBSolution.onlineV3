import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    """Plan tarifaire : par véhicule OU par modèle (génération, phase, variante)."""

    dependencies = [
        ("voiture_location", "0026_plantarifaire"),
        ("voiture_modele", "0019_voituremodele_co2_norme"),
    ]

    operations = [
        migrations.AlterField(
            model_name="plantarifaire",
            name="voiture_exemplaire",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE,
                                    related_name="plans_tarifaires", to="voiture_exemplaire.voitureexemplaire",
                                    help_text="Tarif propre à ce véhicule (prioritaire sur le tarif du modèle).",
                                    verbose_name="Véhicule"),
        ),
        migrations.AddField(
            model_name="plantarifaire",
            name="voiture_modele",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE,
                                    related_name="plans_tarifaires", to="voiture_modele.voituremodele",
                                    help_text="Tarif commun à tous les véhicules de ce modèle, de cette génération et de cette variante.",
                                    verbose_name="Modèle, génération, variante"),
        ),
        migrations.AlterModelOptions(
            name="plantarifaire",
            options={"ordering": ["voiture_modele__nom_modele", "voiture_exemplaire__immatriculation", "circuit",
                                  "nombre_tours", "kilometrage"],
                     "verbose_name": "Plan tarifaire", "verbose_name_plural": "Plans tarifaires"},
        ),
    ]
