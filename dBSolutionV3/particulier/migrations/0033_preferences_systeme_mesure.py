from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0032_depense_adblue"),
    ]

    operations = [
        migrations.AddField(
            model_name="preferencesparticulier", name="systeme_mesure",
            field=models.CharField(choices=[("metrique", "Métrique (kg, mm, bar)"), ("imperial", "Impérial (lb, pouces, psi)")],
                                   default="metrique", max_length=8, verbose_name="Pneus : système de mesure"),
        ),
    ]
