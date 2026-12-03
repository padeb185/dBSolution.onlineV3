# Pays d'établissement : ajout du Royaume-Uni (VAT 20 %, comptabilité UK).

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("societe", "0013_societe_etat_pays_us"),
    ]

    operations = [
        migrations.AlterField(
            model_name="societe",
            name="pays",
            field=models.CharField(
                choices=[('AT', 'Autriche'), ('BE', 'Belgique'), ('BG', 'Bulgarie'), ('CY', 'Chypre'), ('CZ', 'Tchéquie'), ('DE', 'Allemagne'), ('DK', 'Danemark'), ('EE', 'Estonie'), ('ES', 'Espagne'), ('FI', 'Finlande'), ('FR', 'France'), ('GR', 'Grèce'), ('HR', 'Croatie'), ('HU', 'Hongrie'), ('IE', 'Irlande'), ('IT', 'Italie'), ('LT', 'Lituanie'), ('LU', 'Luxembourg'), ('LV', 'Lettonie'), ('MT', 'Malte'), ('NL', 'Pays-Bas'), ('PL', 'Pologne'), ('PT', 'Portugal'), ('RO', 'Roumanie'), ('SE', 'Suède'), ('SI', 'Slovénie'), ('SK', 'Slovaquie'), ('GB', 'Royaume-Uni'), ('US', 'États-Unis')],
                default="BE",
                help_text="Pays d'établissement de la société (TVA, factures, comptabilité).",
                max_length=2,
                verbose_name="Pays",
            ),
        ),
    ]
