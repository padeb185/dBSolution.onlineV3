"""
Compression des fichiers déposés (photos, PDF…) avant leur enregistrement.

- Photos (JPEG, PNG, WebP, HEIC si pillow-heif est installé) : orientation EXIF appliquée,
  métadonnées retirées (dont la position GPS), plus grand côté ramené à 2560 px, JPEG qualité 82
  (PNG / WebP avec transparence : PNG optimisé).
- PDF (si pikepdf est installé) : flux recompressés et images scannées trop grandes réduites
  (plus grand côté 2000 px, JPEG qualité 75), le texte et la mise en page ne changent pas.
- Le fichier compressé n'est gardé que s'il est au moins 5 à 10 % plus petit ; en cas d'erreur, l'original est gardé.

Branché sur pre_save pour tous les modèles (core/apps.py) : seuls les nouveaux fichiers sont traités.
Fichiers déjà enregistrés : python manage.py compresser_fichiers.
"""
import io
import logging
import os

from django.core.files.base import ContentFile

log = logging.getLogger(__name__)

MAX_COTE_PHOTO = 2560
QUALITE_PHOTO = 82
MAX_COTE_PDF = 2000
QUALITE_PDF = 75
TAILLE_MIN = 100 * 1024              # en dessous : rien à gagner
TAILLE_MAX = 80 * 1024 * 1024        # au-delà : on ne touche pas (temps de traitement)
EXT_IMAGES = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}

try:  # HEIC (iPhone) : facultatif
    from pillow_heif import register_heif_opener
    register_heif_opener()
except Exception:  # pragma: no cover
    pass


# ------------------------------------------------------------------ photos
def compresser_image(donnees, nom, garder_format=False):
    """(octets, nouveau_nom) ou None si rien à gagner. garder_format : même extension (fichiers existants)."""
    from PIL import Image, ImageOps
    ext = os.path.splitext(nom)[1].lower()
    with Image.open(io.BytesIO(donnees)) as im:
        if getattr(im, "is_animated", False) and im.n_frames > 1:
            return None
        im = ImageOps.exif_transpose(im)
        if max(im.size) > MAX_COTE_PHOTO:
            im.thumbnail((MAX_COTE_PHOTO, MAX_COTE_PHOTO), Image.LANCZOS)
        transparence = im.mode in ("RGBA", "LA", "P") and (
            im.mode != "P" or "transparency" in im.info)
        sortie = io.BytesIO()
        if (garder_format and ext == ".png") or (transparence and ext in (".png", ".webp")):
            if im.mode not in ("RGB", "RGBA", "L", "LA", "P"):
                im = im.convert("RGBA")
            im.save(sortie, "PNG", optimize=True)
            nouvel_ext = ".png"
        elif garder_format and ext == ".webp":
            im.convert("RGB").save(sortie, "WEBP", quality=QUALITE_PHOTO, method=6)
            nouvel_ext = ".webp"
        else:
            if im.mode != "RGB":
                im = im.convert("RGB")
            im.save(sortie, "JPEG", quality=QUALITE_PHOTO, optimize=True, progressive=True)
            nouvel_ext = ext if garder_format and ext in (".jpg", ".jpeg") else ".jpg"
    octets = sortie.getvalue()
    if len(octets) > len(donnees) * 0.9:   # moins de 10 % de gain : on garde l'original (pas de recompression en boucle)
        return None
    return octets, os.path.splitext(nom)[0] + nouvel_ext


# ------------------------------------------------------------------ PDF
def _reduire_images_pdf(pdf):
    import pikepdf
    from PIL import Image
    vues = set()
    for page in pdf.pages:
        for _nom, brut in page.images.items():
            if brut.objgen in vues:
                continue
            vues.add(brut.objgen)
            try:
                if brut.get("/ImageMask") or brut.get("/SMask") is not None or brut.get("/Mask") is not None:
                    continue
                if brut.get("/Filter") in (pikepdf.Name.JBIG2Decode, pikepdf.Name.CCITTFaxDecode):
                    continue
                img = pikepdf.PdfImage(brut)
                if max(img.width, img.height) <= MAX_COTE_PDF and len(brut.read_raw_bytes()) < 300 * 1024:
                    continue
                pil = img.as_pil_image()
                if pil.mode not in ("RGB", "L"):
                    if pil.mode == "CMYK":
                        continue   # couleurs d'impression : on ne convertit pas
                    pil = pil.convert("RGB")
                if max(pil.size) > MAX_COTE_PDF:
                    pil.thumbnail((MAX_COTE_PDF, MAX_COTE_PDF), Image.LANCZOS)
                sortie = io.BytesIO()
                pil.save(sortie, "JPEG", quality=QUALITE_PDF, optimize=True)
                if len(sortie.getvalue()) >= len(brut.read_raw_bytes()):
                    continue
                brut.write(sortie.getvalue(), filter=pikepdf.Name.DCTDecode)
                brut.Width, brut.Height = pil.size
                brut.ColorSpace = pikepdf.Name.DeviceGray if pil.mode == "L" else pikepdf.Name.DeviceRGB
                brut.BitsPerComponent = 8
                for cle in ("/DecodeParms", "/Decode"):
                    if cle in brut:
                        del brut[cle]
            except Exception as e:   # image exotique : laissée telle quelle
                log.debug("Image PDF non compressée : %s", e)


def compresser_pdf(donnees):
    """Octets du PDF compressé, ou None (pikepdf absent, PDF chiffré / signé, rien à gagner)."""
    try:
        import pikepdf
    except ImportError:
        return None
    with pikepdf.open(io.BytesIO(donnees)) as pdf:
        if pdf.is_encrypted:
            return None
        acro = pdf.Root.get("/AcroForm")
        if acro is not None and acro.get("/SigFlags"):
            return None   # PDF signé : toute modification casserait la signature
        _reduire_images_pdf(pdf)
        sortie = io.BytesIO()
        pdf.remove_unreferenced_resources()
        pdf.save(sortie, compress_streams=True, recompress_flate=True,
                 object_stream_mode=pikepdf.ObjectStreamMode.generate)
    octets = sortie.getvalue()
    return octets if len(octets) < len(donnees) * 0.95 else None


# ------------------------------------------------------------------ générique
def compresser_octets(donnees, nom, garder_format=False):
    """(octets, nom) compressés, ou None si le fichier n'est pas concerné / rien à gagner."""
    if not donnees or len(donnees) < TAILLE_MIN or len(donnees) > TAILLE_MAX:
        return None
    ext = os.path.splitext(nom)[1].lower()
    try:
        if ext == ".pdf" or donnees[:5] == b"%PDF-":
            octets = compresser_pdf(donnees)
            return (octets, nom) if octets else None
        if ext in EXT_IMAGES:
            return compresser_image(donnees, nom, garder_format=garder_format)
    except Exception as e:
        log.warning("Compression impossible pour %s : %s", nom, e)
    return None


def compresser_fichiers_instance(instance):
    """Compresse les nouveaux fichiers (pas encore enregistrés) des FileField / ImageField de l'instance."""
    from django.db.models import FileField
    for champ in instance._meta.concrete_fields:
        if not isinstance(champ, FileField):
            continue
        fichier = getattr(instance, champ.attname, None)
        if not fichier or getattr(fichier, "_committed", True):
            continue   # vide, ou fichier déjà stocké
        try:
            fichier.seek(0)
            donnees = fichier.read()
            fichier.seek(0)
        except Exception:
            continue
        resultat = compresser_octets(donnees, os.path.basename(fichier.name or ""))
        if resultat is None:
            continue
        octets, nom = resultat
        log.info("Fichier compressé : %s (%s → %s octets)", nom, len(donnees), len(octets))
        # Remplace le fichier en attente : il sera écrit par le pre_save du champ (upload_to inchangé)
        setattr(instance, champ.attname, ContentFile(octets, name=nom))


def avant_enregistrement(sender, instance, raw=False, **kwargs):
    if raw:   # chargement de fixtures
        return
    compresser_fichiers_instance(instance)
