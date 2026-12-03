from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_remorque", "0002_alter_remorque_pays"),
        ("voiture_exemplaire", "0045_plaques_canada_mexique_monaco"),
    ]

    operations = [
        migrations.AlterField(
            model_name="remorque",
            name="pays",
            field=models.CharField(blank=True, choices=[('Belgique', 'Belgique'), ('Luxembourg', 'Luxembourg'), ('Pays-Bas', 'Pays-Bas'), ('Allemagne', 'Allemagne'), ('France', 'France'), ('Autriche', 'Autriche'), ('Irlande', 'Irlande'), ('Italie', 'Italie'), ('Espagne', 'Espagne'), ('Portugal', 'Portugal'), ('Grèce', 'Grèce'), ('Chypre', 'Chypre'), ('Malte', 'Malte'), ('Danemark', 'Danemark'), ('Suède', 'Suède'), ('Finlande', 'Finlande'), ('Estonie', 'Estonie'), ('Lettonie', 'Lettonie'), ('Lituanie', 'Lituanie'), ('Pologne', 'Pologne'), ('Tchéquie', 'Tchéquie'), ('Slovaquie', 'Slovaquie'), ('Hongrie', 'Hongrie'), ('Slovénie', 'Slovénie'), ('Croatie', 'Croatie'), ('Roumanie', 'Roumanie'), ('Bulgarie', 'Bulgarie'), ('Royaume-Uni', 'Royaume-Uni'), ('Norvège', 'Norvège'), ('Suisse', 'Suisse'), ('Monaco', 'Monaco'), ('États-Unis', 'États-Unis'), ('Canada', 'Canada'), ('Mexique', 'Mexique')], default="Belgique", max_length=20, verbose_name="Pays de la plaque"),
        ),
    ]
