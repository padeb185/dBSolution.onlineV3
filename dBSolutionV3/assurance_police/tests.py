import json
from unittest import mock

from django.test import SimpleTestCase, override_settings

from . import lecture


class NormalisationTests(SimpleTestCase):
    def test_valeurs(self):
        r = lecture.normaliser({
            "compagnie": "AG Insurance", "numero_contrat": "PL 123/456", "immatriculation": "1-ABC-234",
            "date_debut": "01/03/2026", "date_fin": "2027-02-28", "type_couverture": "Omnium",
            "prime_annuelle": "1.234,56 €", "prime_mensuelle": None, "franchise": "250",
            "franchise_detail": "10 % min 250 €", "bonus_malus": "-2", "frequence_paiement": "annuel",
            "mode_paiement": "Domiciliation", "carte_verte_debut": "2026-03-01", "carte_verte_fin": "31.03.2027"})
        self.assertEqual(r["date_debut"], "2026-03-01")
        self.assertEqual(r["carte_verte_fin"], "2027-03-31")
        self.assertEqual((r["prime_annuelle"], r["prime_mensuelle"]), ("1234.56", "102.88"))
        self.assertEqual(r["type_couverture"], "omnium")
        self.assertEqual(r["mode_paiement"], "domiciliation")
        self.assertEqual((r["franchise"], r["bonus_malus"]), ("250.00", "-2"))
        self.assertEqual(lecture.plaque(r["immatriculation"]), "1ABC234")

    def test_incoherences_et_vide(self):
        r = lecture.normaliser({"prime_annuelle": "600", "prime_mensuelle": "55", "type_couverture": "tous risques",
                                "bonus_malus": "abc", "date_debut": "demain"})
        self.assertEqual(r["prime_mensuelle"], "50.00")       # mensuelle recalculée : annuelle / 12
        self.assertEqual((r["type_couverture"], r["bonus_malus"], r["date_debut"]), ("", "", ""))
        self.assertEqual(lecture.normaliser(None)["numero_contrat"], "")

    def test_type_media(self):
        self.assertEqual(lecture.type_media(b"%PDF-1.7 ..."), "application/pdf")
        self.assertEqual(lecture.type_media(b"\xff\xd8\xff\xe0"), "image/jpeg")
        self.assertEqual(lecture.type_media(b"GIF89a"), "")


@override_settings(ANTHROPIC_API_KEY="cle-test")
class LectureApiTests(SimpleTestCase):
    def test_lecture_pdf(self):
        reponse = mock.Mock()
        reponse.raise_for_status.return_value = None
        reponse.json.return_value = {"content": [{"type": "text", "text": 'Voici : {"numero_contrat": "X1", '
                                                  '"prime_mensuelle": "41,50", "frequence_paiement": "mensuel"}'}]}
        with mock.patch("requests.post", return_value=reponse) as post:
            r = lecture.lire(b"%PDF-1.4 contenu", "police")
        bloc = post.call_args.kwargs["json"]["messages"][0]["content"][0]
        self.assertEqual((bloc["type"], bloc["source"]["media_type"]), ("document", "application/pdf"))
        self.assertEqual((r["numero_contrat"], r["prime_mensuelle"], r["prime_annuelle"]), ("X1", "41.50", "498.00"))

    def test_format_refuse(self):
        with self.assertRaises(lecture.LectureImpossible):
            lecture.lire(b"GIF89a....", "police")
