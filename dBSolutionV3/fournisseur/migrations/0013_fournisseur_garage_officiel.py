import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("fournisseur", "0012_taux_tva_defaut_pays_tenant"),
        ("garage_officiel", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="fournisseur",
            name="numero_tva",
            field=models.CharField(blank=True, help_text="Obligatoire dans le formulaire ; vide seulement pour un garage officiel sans numéro de TVA.", max_length=20, null=True, unique=True, verbose_name="Numéro de TVA"),
        ),
        migrations.AddField(
            model_name="fournisseur",
            name="garage_officiel",
            field=models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="fournisseur", to="garage_officiel.garageofficiel", verbose_name="Garage officiel"),
        ),
    ]
