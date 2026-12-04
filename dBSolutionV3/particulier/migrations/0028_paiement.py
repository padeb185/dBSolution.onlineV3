from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0027_plaque_personnalisee"),
    ]

    operations = [
        migrations.AddField(
            model_name="cartecarburantparticulier", name="reseau",
            field=models.CharField(blank=True, max_length=20, verbose_name="Réseau"),
        ),
        migrations.AddField(
            model_name="locationparticulier", name="loueur_compte",
            field=models.CharField(blank=True, max_length=40, verbose_name="Compte bancaire du loueur",
                                   help_text="IBAN, ou code pays devant un compte hors IBAN (US 021000021 123456789)."),
        ),
        migrations.AddField(
            model_name="locationparticulier", name="loueur_bic",
            field=models.CharField(blank=True, max_length=11, verbose_name="BIC du loueur"),
        ),
        migrations.AddField(
            model_name="venteparticulier", name="vendeur_compte",
            field=models.CharField(blank=True, max_length=40, verbose_name="Compte bancaire du vendeur",
                                   help_text="IBAN, ou code pays devant un compte hors IBAN (US 021000021 123456789)."),
        ),
        migrations.AddField(
            model_name="venteparticulier", name="vendeur_bic",
            field=models.CharField(blank=True, max_length=11, verbose_name="BIC du vendeur"),
        ),
    ]
