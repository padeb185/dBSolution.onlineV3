from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('voiture_boite', '0006_alter_voitureboite_qualite_huile'),
        ('voiture_moteur', '0011_tolerancemoteur'),
    ]

    operations = [
        migrations.AddField(
            model_name='voitureboite',
            name='voitures_moteurs',
            field=models.ManyToManyField(blank=True, related_name='boites_compatibles', to='voiture_moteur.moteurvoiture', verbose_name='Moteurs associés'),
        ),
    ]
