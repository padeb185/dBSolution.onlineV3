from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("compta", "0015_independant_pays"),
    ]

    operations = [
        migrations.AddField(
            model_name="immobilisation",
            name="reprise",
            field=models.BooleanField(
                default=False, verbose_name="Bien repris (déjà en possession)",
                help_text="Acheté et payé avant l'utilisation de CarsCosts : pas d'écriture d'achat ni de paiement, "
                          "seuls les amortissements restants et la cession sont comptabilisés."),
        ),
    ]
