from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_moteur", "0008_moteurvoiture_architecture"),
    ]

    operations = [
        migrations.AddField(
            model_name="moteurvoiture",
            name="alesage_mm",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=6, null=True, verbose_name="Alésage (mm)"),
        ),
        migrations.AddField(
            model_name="moteurvoiture",
            name="course_mm",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=6, null=True, verbose_name="Course (mm)"),
        ),
        migrations.AddField(
            model_name="moteurvoiture",
            name="taux_compression",
            field=models.DecimalField(blank=True, decimal_places=1, help_text="Exemple : 10,5 pour 10,5:1", max_digits=4, null=True, verbose_name="Taux de compression"),
        ),
    ]
