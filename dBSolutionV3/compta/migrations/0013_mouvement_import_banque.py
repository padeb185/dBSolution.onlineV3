from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("compta", "0012_immobilisation_nature"),
    ]

    operations = [
        migrations.AddField(
            model_name="mouvementtresorerie",
            name="reference_import",
            field=models.CharField(blank=True, db_index=True, editable=False, max_length=60, verbose_name="Référence bancaire"),
        ),
        migrations.AddField(
            model_name="mouvementtresorerie",
            name="contrepartie_nom",
            field=models.CharField(blank=True, max_length=120, verbose_name="Nom de la contrepartie"),
        ),
        migrations.AddField(
            model_name="mouvementtresorerie",
            name="contrepartie_iban",
            field=models.CharField(blank=True, max_length=34, verbose_name="Compte de la contrepartie"),
        ),
    ]
