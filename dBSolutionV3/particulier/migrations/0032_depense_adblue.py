from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0031_vtc"),
    ]

    operations = [
        migrations.AlterField(
            model_name="depense", name="categorie",
            field=models.CharField(choices=[
                ("taxe", "Taxe de circulation / vignette"), ("assurance", "Assurance"), ("parking", "Parking / péage"),
                ("lavage", "Lavage"), ("accessoire", "Accessoires / équipements"), ("amende", "Amende"),
                ("financement", "Crédit / leasing"), ("adblue", "AdBlue"), ("autre", "Autre")],
                max_length=15, verbose_name="Catégorie"),
        ),
    ]
