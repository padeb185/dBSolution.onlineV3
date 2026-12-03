"""
Déplace les systèmes de freinage de type « Tambours » enregistrés dans les freins avant
(voiture_freins_av) et arrière (voiture_freins_ar) vers le catalogue des tambours, avec leurs
modèles et exemplaires liés, puis supprime les anciennes fiches. Exécuté dans chaque tenant.
"""
from django.db import migrations

CHAMPS = ("designation", "diametre_tambour", "diametre_max_tambour", "epaisseur_garnitures",
          "epaisseur_min_garnitures", "nombre_trous", "entraxe", "alesage", "remarques", "societe_id")


def migrer(apps, schema_editor):
    Tambour = apps.get_model("voiture_freins_tambours", "VoitureFreinsTambour")
    sources = (
        ("AV", apps.get_model("voiture_freins_av", "VoitureFreinsAV"), "marque_disques_av", "numero_oem_disques_av"),
        ("AR", apps.get_model("voiture_freins_ar", "VoitureFreinsAR"), "marque_disques_ar", "numero_oem_disques_ar"),
    )
    for essieu, Ancien, champ_marque, champ_oem in sources:
        for ancien in Ancien.objects.filter(type_frein="TAMBOUR"):
            t = Tambour.objects.create(
                essieu=essieu,
                marque_tambour=getattr(ancien, champ_marque) or "",
                numero_oem_tambour=getattr(ancien, champ_oem) or "",
                **{c: getattr(ancien, c) for c in CHAMPS},
            )
            Tambour.objects.filter(pk=t.pk).update(created_at=ancien.created_at, updated_at=ancien.updated_at)
            t.voitures_modeles.set(ancien.voitures_modeles.all())
            t.voitures_exemplaires.set(ancien.voitures_exemplaires.all())
            ancien.delete()


def annuler(apps, schema_editor):
    Tambour = apps.get_model("voiture_freins_tambours", "VoitureFreinsTambour")
    classes = {"AV": (apps.get_model("voiture_freins_av", "VoitureFreinsAV"), "marque_disques_av", "numero_oem_disques_av"),
               "AR": (apps.get_model("voiture_freins_ar", "VoitureFreinsAR"), "marque_disques_ar", "numero_oem_disques_ar")}
    for t in Tambour.objects.all():
        Ancien, champ_marque, champ_oem = classes[t.essieu]
        a = Ancien.objects.create(type_frein="TAMBOUR", **{champ_marque: t.marque_tambour or None,
                                                           champ_oem: t.numero_oem_tambour or None},
                                  **{c: getattr(t, c) for c in CHAMPS})
        a.voitures_modeles.set(t.voitures_modeles.all())
        a.voitures_exemplaires.set(t.voitures_exemplaires.all())
        t.delete()


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_freins_tambours", "0001_initial"),
        ("voiture_freins_av", "0011_freins_av_percage"),
        ("voiture_freins_ar", "0011_freins_ar_percage"),
    ]

    operations = [
        migrations.RunPython(migrer, annuler),
    ]
