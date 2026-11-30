from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("entretien", "0070_pays_defaut_tenant"),
    ]

    operations = [
        migrations.AddField(
            model_name="entretien",
            name="type_entretien",
            field=models.CharField(
                choices=[("PETIT", "Petit entretien"), ("GRAND", "Grand entretien"), ("COMPLET", "Entretien complet"), ("BOITE_MAN", "Entretien boîte manuelle"), ("BOITE_AUTO", "Entretien boîte automatique")],
                default="COMPLET",
                max_length=10,
                verbose_name="Type d'entretien",
            ),
        ),
    ]
