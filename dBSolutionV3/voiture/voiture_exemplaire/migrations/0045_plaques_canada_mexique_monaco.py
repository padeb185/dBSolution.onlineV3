from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0044_plaques_usa"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voitureexemplaire",
            name="pays",
            field=models.CharField(blank=True, choices=[('Belgique', 'Belgique'), ('Luxembourg', 'Luxembourg'), ('Pays-Bas', 'Pays-Bas'), ('Allemagne', 'Allemagne'), ('France', 'France'), ('Autriche', 'Autriche'), ('Irlande', 'Irlande'), ('Italie', 'Italie'), ('Espagne', 'Espagne'), ('Portugal', 'Portugal'), ('Grèce', 'Grèce'), ('Chypre', 'Chypre'), ('Malte', 'Malte'), ('Danemark', 'Danemark'), ('Suède', 'Suède'), ('Finlande', 'Finlande'), ('Estonie', 'Estonie'), ('Lettonie', 'Lettonie'), ('Lituanie', 'Lituanie'), ('Pologne', 'Pologne'), ('Tchéquie', 'Tchéquie'), ('Slovaquie', 'Slovaquie'), ('Hongrie', 'Hongrie'), ('Slovénie', 'Slovénie'), ('Croatie', 'Croatie'), ('Roumanie', 'Roumanie'), ('Bulgarie', 'Bulgarie'), ('Royaume-Uni', 'Royaume-Uni'), ('Norvège', 'Norvège'), ('Suisse', 'Suisse'), ('Monaco', 'Monaco'), ('États-Unis', 'États-Unis'), ('Canada', 'Canada'), ('Mexique', 'Mexique')], max_length=20, null=True),
        ),
        migrations.AddField(
            model_name="voitureexemplaire",
            name="region_plaque",
            field=models.CharField(blank=True, default="", max_length=3, verbose_name="Province / État (plaque)",
                                   help_text="Canada : province ou territoire ; Mexique : État. Imprimé en haut de la plaque."),
        ),
    ]
