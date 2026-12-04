from django.db import migrations


class Migration(migrations.Migration):
    """Modèles triés par ordre alphabétique par défaut (aucun changement de table)."""

    dependencies = [
        ("voiture_modele", "0015_voituremodele_unique_generation_phase"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="voituremodele",
            options={"ordering": ["nom_modele", "annee_debut", "mois_debut", "generation", "phase", "nom_variante"]},
        ),
    ]
