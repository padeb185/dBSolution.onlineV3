from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_exemplaire", "0043_alter_voitureexemplaire_kilometres_entretien"),
    ]

    operations = [
        migrations.AlterField(
            model_name="voitureexemplaire",
            name="pays",
            field=models.CharField(blank=True, choices=[('Belgique', 'Belgique'), ('Luxembourg', 'Luxembourg'), ('Pays-Bas', 'Pays-Bas'), ('Allemagne', 'Allemagne'), ('France', 'France'), ('Autriche', 'Autriche'), ('Irlande', 'Irlande'), ('Italie', 'Italie'), ('Espagne', 'Espagne'), ('Portugal', 'Portugal'), ('Grèce', 'Grèce'), ('Chypre', 'Chypre'), ('Malte', 'Malte'), ('Danemark', 'Danemark'), ('Suède', 'Suède'), ('Finlande', 'Finlande'), ('Estonie', 'Estonie'), ('Lettonie', 'Lettonie'), ('Lituanie', 'Lituanie'), ('Pologne', 'Pologne'), ('Tchéquie', 'Tchéquie'), ('Slovaquie', 'Slovaquie'), ('Hongrie', 'Hongrie'), ('Slovénie', 'Slovénie'), ('Croatie', 'Croatie'), ('Roumanie', 'Roumanie'), ('Bulgarie', 'Bulgarie'), ('Royaume-Uni', 'Royaume-Uni'), ('Norvège', 'Norvège'), ('Suisse', 'Suisse'), ('États-Unis', 'États-Unis')], max_length=20, null=True),
        ),
        migrations.AddField(
            model_name="voitureexemplaire",
            name="etat_us",
            field=models.CharField(blank=True, choices=[('AL', 'Alabama'), ('AK', 'Alaska'), ('AZ', 'Arizona'), ('AR', 'Arkansas'), ('CA', 'California'), ('CO', 'Colorado'), ('CT', 'Connecticut'), ('DE', 'Delaware'), ('DC', 'District of Columbia'), ('FL', 'Florida'), ('GA', 'Georgia'), ('HI', 'Hawaii'), ('ID', 'Idaho'), ('IL', 'Illinois'), ('IN', 'Indiana'), ('IA', 'Iowa'), ('KS', 'Kansas'), ('KY', 'Kentucky'), ('LA', 'Louisiana'), ('ME', 'Maine'), ('MD', 'Maryland'), ('MA', 'Massachusetts'), ('MI', 'Michigan'), ('MN', 'Minnesota'), ('MS', 'Mississippi'), ('MO', 'Missouri'), ('MT', 'Montana'), ('NE', 'Nebraska'), ('NV', 'Nevada'), ('NH', 'New Hampshire'), ('NJ', 'New Jersey'), ('NM', 'New Mexico'), ('NY', 'New York'), ('NC', 'North Carolina'), ('ND', 'North Dakota'), ('OH', 'Ohio'), ('OK', 'Oklahoma'), ('OR', 'Oregon'), ('PA', 'Pennsylvania'), ('PR', 'Puerto Rico'), ('RI', 'Rhode Island'), ('SC', 'South Carolina'), ('SD', 'South Dakota'), ('TN', 'Tennessee'), ('TX', 'Texas'), ('UT', 'Utah'), ('VT', 'Vermont'), ('VA', 'Virginia'), ('WA', 'Washington'), ('WV', 'West Virginia'), ('WI', 'Wisconsin'), ('WY', 'Wyoming')], default="", max_length=2,
                                   verbose_name="État (USA)"),
        ),
        migrations.AddField(
            model_name="voitureexemplaire",
            name="comte_us",
            field=models.CharField(blank=True, default="", max_length=60, verbose_name="Comté (USA)"),
        ),
    ]
