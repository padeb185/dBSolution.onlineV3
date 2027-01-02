from django.db import migrations, models


def cote(nom):
    return models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True, verbose_name=nom)


class Migration(migrations.Migration):
    """Piston : 3 hauteurs × 2 axes, comme la chemise. L'ancien Ø de jupe (perpendiculaire à l'axe de piston)
    devient la mesure « bas – axe B » : aucune valeur n'est perdue."""

    dependencies = [
        ("metrologie_moteur", "0008_metrologie_preparation"),
    ]

    operations = [
        migrations.RenameField(model_name="mesurecylindre", old_name="piston_diametre", new_name="piston_bas_b"),
        migrations.AlterField(model_name="mesurecylindre", name="piston_bas_b", field=cote("Piston bas (jupe) – axe B")),
        migrations.AddField(model_name="mesurecylindre", name="piston_haut_a", field=cote("Piston haut – axe A")),
        migrations.AddField(model_name="mesurecylindre", name="piston_haut_b", field=cote("Piston haut – axe B")),
        migrations.AddField(model_name="mesurecylindre", name="piston_milieu_a", field=cote("Piston milieu – axe A")),
        migrations.AddField(model_name="mesurecylindre", name="piston_milieu_b", field=cote("Piston milieu – axe B")),
        migrations.AddField(model_name="mesurecylindre", name="piston_bas_a", field=cote("Piston bas (jupe) – axe A")),
    ]
