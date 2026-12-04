from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("facture", "0021_taux_tva_defaut_pays_tenant"),
    ]

    operations = [
        migrations.AlterField(
            model_name="paiementfacture",
            name="mode",
            field=models.CharField(choices=[("ESPECES", "Espèces (caisse)"), ("VIREMENT", "Virement bancaire"),
                                            ("CARTE", "Carte bancaire / Bancontact"), ("CHEQUE", "Chèque"),
                                            ("AUTRE", "Autre (banque)"), ("CAUTION", "Retenue sur la caution")],
                                   default="VIREMENT", max_length=10, verbose_name="Mode de paiement"),
        ),
    ]
