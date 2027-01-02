# Données de paie propres aux pays européens (utilisateurs/paie_ue)
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('utilisateurs', '0027_alter_utilisateur_role'),
    ]

    operations = [
        migrations.AddField(
            model_name='paieutilisateur',
            name='parametres_pays',
            field=models.JSONField(blank=True, default=dict, verbose_name='Données de paie du pays'),
        ),
    ]
