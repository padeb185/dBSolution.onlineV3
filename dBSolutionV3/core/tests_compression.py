import io

from django.test import SimpleTestCase


def _photo(taille=(4000, 3000), fmt="JPEG", mode="RGB"):
    """Image de bruit (taille réaliste après encodage)."""
    import random
    from PIL import Image
    rnd = random.Random(1)
    petite = Image.frombytes(mode, (taille[0] // 8, taille[1] // 8),
                             bytes(rnd.randrange(256) for _ in range(taille[0] // 8 * taille[1] // 8 * len(mode))))
    im = petite.resize(taille, Image.BILINEAR)
    b = io.BytesIO()
    im.save(b, fmt, quality=98) if fmt == "JPEG" else im.save(b, fmt)
    return b.getvalue()


class CompressionTests(SimpleTestCase):
    def test_photo_reduite(self):
        from PIL import Image
        from core.compression import compresser_octets
        donnees = _photo()
        octets, nom = compresser_octets(donnees, "ticket.jpeg")
        self.assertLess(len(octets), len(donnees))
        self.assertEqual(nom, "ticket.jpg")
        self.assertEqual(max(Image.open(io.BytesIO(octets)).size), 2560)

    def test_png_sans_transparence_devient_jpeg(self):
        from core.compression import compresser_octets
        res = compresser_octets(_photo((3000, 2000), "PNG"), "photo.png")
        self.assertIsNotNone(res)
        self.assertEqual(res[1], "photo.jpg")

    def test_png_transparent_reste_png(self):
        from core.compression import compresser_octets
        res = compresser_octets(_photo((3000, 2000), "PNG", "RGBA"), "logo.png")
        self.assertTrue(res is None or res[1] == "logo.png")

    def test_garder_format(self):
        from core.compression import compresser_octets
        res = compresser_octets(_photo((3000, 2000), "PNG"), "photo.png", garder_format=True)
        self.assertTrue(res is None or res[1] == "photo.png")

    def test_petit_fichier_ignore(self):
        from core.compression import compresser_octets
        self.assertIsNone(compresser_octets(b"x" * 1000, "a.jpg"))

    def test_fichier_invalide_ignore(self):
        from core.compression import compresser_octets
        self.assertIsNone(compresser_octets(b"pas une image" * 20000, "a.jpg"))

    def test_pdf_scan_reduit(self):
        from core.compression import compresser_octets
        try:
            import pikepdf  # noqa
        except ImportError:
            self.skipTest("pikepdf absent")
        from PIL import Image
        im = Image.open(io.BytesIO(_photo((4000, 5600))))
        b = io.BytesIO()
        im.save(b, "PDF", resolution=400)
        res = compresser_octets(b.getvalue(), "facture.pdf")
        self.assertIsNotNone(res)
        self.assertLess(len(res[0]), len(b.getvalue()))
        self.assertTrue(res[0].startswith(b"%PDF-"))


class CompressionModeleTests(SimpleTestCase):
    def test_nouveau_fichier_du_modele_compresse(self):
        """Un fichier déposé (non encore enregistré) est remplacé par sa version compressée."""
        from django.core.files.uploadedfile import SimpleUploadedFile
        from core.compression import compresser_fichiers_instance
        from maintenance.maintenance_externe.models import MaintenanceExterne
        donnees = _photo()
        m = MaintenanceExterne()
        m.facture_fichier = SimpleUploadedFile("facture.jpeg", donnees, content_type="image/jpeg")
        compresser_fichiers_instance(m)
        self.assertFalse(m.facture_fichier._committed)
        self.assertEqual(m.facture_fichier.name, "facture.jpg")
        self.assertLess(m.facture_fichier.size, len(donnees))
