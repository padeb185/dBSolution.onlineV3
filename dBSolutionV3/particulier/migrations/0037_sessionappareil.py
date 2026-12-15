import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('particulier', '0036_facturation_stores'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='SessionAppareil',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('appareil_id', models.CharField(db_index=True, max_length=64, verbose_name="Identifiant de l'appareil")),
                ('nom', models.CharField(blank=True, max_length=100, verbose_name='Appareil')),
                ('plateforme', models.CharField(blank=True, max_length=10, verbose_name='Plateforme')),
                ('empreinte_acces', models.CharField(max_length=64, unique=True)),
                ('acces_expire', models.DateTimeField()),
                ('empreinte_renouvellement', models.CharField(max_length=64, unique=True)),
                ('renouvellement_precedent', models.CharField(blank=True, db_index=True, max_length=64)),
                ('renouvellement_expire', models.DateTimeField()),
                ('empreinte_mdp', models.CharField(max_length=64)),
                ('ip', models.GenericIPAddressField(blank=True, null=True, verbose_name='Adresse IP')),
                ('cree_le', models.DateTimeField(auto_now_add=True, verbose_name='Connecté le')),
                ('derniere_activite', models.DateTimeField(auto_now_add=True, verbose_name='Dernière activité')),
                ('revoque_le', models.DateTimeField(blank=True, null=True, verbose_name='Déconnecté le')),
                ('motif_revocation', models.CharField(blank=True, max_length=30, verbose_name='Motif')),
                ('utilisateur', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sessions_appareil', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'Appareil connecté',
                'verbose_name_plural': 'Appareils connectés',
                'ordering': ['-derniere_activite'],
            },
        ),
    ]
