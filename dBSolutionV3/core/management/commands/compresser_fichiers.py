"""
Compresse les fichiers déjà enregistrés dans MEDIA_ROOT (photos, PDF), sans changer leur nom ni leur format.

    python manage.py compresser_fichiers              # simulation : liste ce qui serait gagné
    python manage.py compresser_fichiers --appliquer  # réécrit les fichiers plus petits
    python manage.py compresser_fichiers --dossier particulier --appliquer

Faites une sauvegarde de media/ avant --appliquer.
"""
import os
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from core.compression import EXT_IMAGES, compresser_octets


class Command(BaseCommand):
    help = "Compresse les photos et PDF déjà déposés (simulation par défaut, --appliquer pour réécrire)."

    def add_arguments(self, parser):
        parser.add_argument("--appliquer", action="store_true", help="Réécrire les fichiers (sinon : simulation).")
        parser.add_argument("--dossier", default="", help="Sous-dossier de MEDIA_ROOT à traiter (défaut : tout).")

    def handle(self, *args, **opts):
        racine = Path(settings.MEDIA_ROOT) / opts["dossier"]
        if not racine.is_dir():
            self.stderr.write(f"Dossier introuvable : {racine}")
            return
        nb = avant_total = apres_total = 0
        for chemin in sorted(racine.rglob("*")):
            ext = chemin.suffix.lower()
            if not chemin.is_file() or chemin.is_symlink() or (ext != ".pdf" and ext not in EXT_IMAGES):
                continue
            donnees = chemin.read_bytes()
            resultat = compresser_octets(donnees, chemin.name, garder_format=True)
            if resultat is None or resultat[1] != chemin.name:
                continue
            octets = resultat[0]
            nb += 1
            avant_total += len(donnees)
            apres_total += len(octets)
            self.stdout.write(f"{chemin.relative_to(settings.MEDIA_ROOT)} : {len(donnees) // 1024} Ko → {len(octets) // 1024} Ko")
            if opts["appliquer"]:
                temporaire = chemin.with_name(chemin.name + ".tmp-compression")
                temporaire.write_bytes(octets)
                os.replace(temporaire, chemin)   # remplacement atomique
        gain = avant_total - apres_total
        mode = "compressés" if opts["appliquer"] else "compressibles (simulation, --appliquer pour réécrire)"
        self.stdout.write(self.style.SUCCESS(
            f"{nb} fichier(s) {mode} : {avant_total // 1024} Ko → {apres_total // 1024} Ko (gain {gain // 1024} Ko)"))
