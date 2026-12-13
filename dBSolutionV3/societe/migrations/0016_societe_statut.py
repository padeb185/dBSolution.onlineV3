from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("societe", "0015_societe_pays_ch"),
    ]

    operations = [
        migrations.AddField(
            model_name="societe",
            name="statut",
            field=models.CharField(
                choices=[("societe", "Société (personne morale)"), ("independant", "Indépendant (personne physique)")],
                default="societe",
                help_text="Indépendant (personne physique, Belgique) : comptabilité simplifiée – journaux des achats, des ventes et financier, inventaire –, résultat de l'indépendant, cotisations sociales et IPP estimés.",
                max_length=12,
                verbose_name="Statut",
            ),
        ),
    ]
