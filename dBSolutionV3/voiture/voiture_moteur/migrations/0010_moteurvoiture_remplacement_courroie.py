from django.db import migrations, models


def remplir(apps, schema_editor):
    """Moteurs à courroie existants : préconisation constructeur du référentiel (champs vides seulement)."""
    from voiture.voiture_moteur.data.courroies import remplacement_courroie
    MoteurVoiture = apps.get_model("voiture_moteur", "MoteurVoiture")
    a_jour = []
    for m in MoteurVoiture.objects.filter(distribution="COURROIE", remplacement_courroie_km__isnull=True,
                                          remplacement_courroie_ans__isnull=True):
        km, ans = remplacement_courroie(m.motoriste, m.code_moteur, m.distribution)
        if km or ans:
            m.remplacement_courroie_km, m.remplacement_courroie_ans = km, ans
            a_jour.append(m)
    MoteurVoiture.objects.bulk_update(a_jour, ["remplacement_courroie_km", "remplacement_courroie_ans"], batch_size=500)


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_moteur", "0009_moteurvoiture_cotes"),
    ]

    operations = [
        migrations.AddField(
            model_name="moteurvoiture",
            name="remplacement_courroie_km",
            field=models.PositiveIntegerField(
                blank=True, null=True, verbose_name="Remplacement courroie (km)",
                help_text="Kilométrage constructeur avant remplacement de la courroie de distribution."),
        ),
        migrations.AddField(
            model_name="moteurvoiture",
            name="remplacement_courroie_ans",
            field=models.PositiveSmallIntegerField(
                blank=True, null=True, verbose_name="Remplacement courroie (années)",
                help_text="Nombre d'années constructeur avant remplacement (le premier des deux termes atteint)."),
        ),
        migrations.RunPython(remplir, migrations.RunPython.noop),
    ]
