# Système de mesure par utilisateur (pneus : kg / lb, km/h / mph, dimensions US) – 10/12/2026

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('utilisateurs', '0023_paie_france_royaume_uni_etats_unis'),
    ]

    operations = [
        migrations.AddField(
            model_name='utilisateur',
            name='systeme_mesure',
            field=models.CharField(blank=True, choices=[('', 'Automatique (selon le pays de la société)'), ('metrique', 'Métrique (km, kg, mm, bar, km/h)'), ('imperial', 'Impérial / US (miles, livres, pouces, psi, mph)')], default='', help_text='Automatique : impérial pour une société établie aux États-Unis ; vitesses en mph au Royaume-Uni.', max_length=8, verbose_name='Système de mesure'),
        ),
    ]
