from django.db import migrations, models


def initialiser(apps, schema_editor):
    """Numérote les entretiens existants (par véhicule et par type) et remplit les compteurs du véhicule."""
    Entretien = apps.get_model("entretien", "Entretien")
    VoitureExemplaire = apps.get_model("voiture_exemplaire", "VoitureExemplaire")

    rangs = {}
    for e in Entretien.objects.exclude(voiture_exemplaire_id=None).order_by("date", "created_at", "pk"):
        cle = (e.voiture_exemplaire_id, e.type_entretien)
        rangs[cle] = rangs.get(cle, 0) + 1
        Entretien.objects.filter(pk=e.pk).update(numero=rangs[cle])

    totaux = {}
    for (vid, type_), n in rangs.items():
        t = totaux.setdefault(vid, {"nb_entretiens": 0, "nb_petits_entretiens": 0, "nb_grands_entretiens": 0})
        if type_ in ("PETIT", "GRAND", "COMPLET"):
            t["nb_entretiens"] += n
        if type_ == "PETIT":
            t["nb_petits_entretiens"] += n
        if type_ == "GRAND":
            t["nb_grands_entretiens"] += n
    for vid, valeurs in totaux.items():
        VoitureExemplaire.objects.filter(pk=vid).update(**valeurs)


class Migration(migrations.Migration):

    dependencies = [
        ("entretien", "0071_entretien_type_entretien"),
        ("voiture_exemplaire", "0042_compteurs_entretiens"),
    ]

    operations = [
        migrations.AddField(
            model_name="entretien",
            name="numero",
            field=models.PositiveIntegerField(
                blank=True, editable=False, null=True,
                help_text="Rang de l'entretien pour ce véhicule, dans son type (petit / grand / …)",
                verbose_name="Numéro d'entretien",
            ),
        ),
        migrations.RunPython(initialiser, migrations.RunPython.noop),
    ]
