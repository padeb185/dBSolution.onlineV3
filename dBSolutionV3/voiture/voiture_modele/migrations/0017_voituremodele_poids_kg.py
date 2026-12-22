from django.db import migrations, models


class Migration(migrations.Migration):
    """Poids (masse en ordre de marche) de la variante : calcul des taxes du simulateur d'achat."""

    dependencies = [
        ("voiture_modele", "0016_voituremodele_ordre_alphabetique"),
    ]

    operations = [
        migrations.AddField(
            model_name="voituremodele",
            name="poids_kg",
            field=models.PositiveIntegerField(
                blank=True, null=True, verbose_name="Poids (kg)",
                help_text="Masse en ordre de marche de la variante ; sert au calcul des taxes (simulateur d'achat).",
            ),
        ),
    ]
