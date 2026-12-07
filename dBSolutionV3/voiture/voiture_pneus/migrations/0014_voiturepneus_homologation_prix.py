from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_pneus", "0013_alter_voiturepneus_indice_charge"),
    ]

    operations = [
        migrations.AddField(
            model_name="voiturepneus", name="homologation",
            field=models.CharField(blank=True, default="", max_length=150, verbose_name="Homologation constructeur",
                                   help_text="Ex. * (BMW, Mini), MO (Mercedes-Benz), AO (Audi) : pneu conseillé par ce constructeur."),
        ),
        migrations.AddField(
            model_name="voiturepneus", name="prix_indicatif",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True,
                                      verbose_name="Prix approximatif TVAC (€)",
                                      help_text="Par pneu ; ordre de grandeur constaté chez les sites marchands ou estimé."),
        ),
        migrations.AddField(
            model_name="voiturepneus", name="prix_mode",
            field=models.CharField(blank=True, default="", max_length=12, verbose_name="Origine du prix",
                                   choices=[("releve", "Prix constaté"), ("estimation", "Prix estimé"), ("saisie", "Prix saisi")]),
        ),
    ]
