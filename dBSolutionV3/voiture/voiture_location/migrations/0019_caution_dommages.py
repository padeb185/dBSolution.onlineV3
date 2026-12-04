import uuid
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_location", "0018_reversementlocation"),
    ]

    operations = [
        migrations.AddField(
            model_name="location", name="caution_montant",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True,
                                      validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                      verbose_name="Montant de la caution (€)", help_text="Vide ou 0 : pas de caution."),
        ),
        migrations.AddField(
            model_name="location", name="caution_mode",
            field=models.CharField(choices=[('ESPECES', 'Espèces (caisse)'), ('VIREMENT', 'Virement bancaire'), ('CARTE', 'Carte bancaire / Bancontact'), ('CHEQUE', 'Chèque'), ('AUTRE', 'Autre (banque)')], default="VIREMENT", max_length=10, verbose_name="Caution payée par",
                                   help_text="Espèces : reçue en caisse ; virement, carte, chèque : reçue en banque."),
        ),
        migrations.AddField(
            model_name="location", name="caution_date",
            field=models.DateField(blank=True, null=True, verbose_name="Caution reçue le",
                                   help_text="Vide : caution attendue (pas encore reçue)."),
        ),
        migrations.AddField(
            model_name="location", name="caution_retenue",
            field=models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10,
                                      validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                      verbose_name="Montant retenu sur la caution (€)",
                                      help_text="Encaissé pour couvrir les réparations ; le reste est restitué au client."),
        ),
        migrations.AddField(
            model_name="location", name="caution_date_cloture",
            field=models.DateField(blank=True, null=True, verbose_name="Caution clôturée le",
                                   help_text="Date de la restitution (ou de l'encaissement total)."),
        ),
        migrations.AddField(
            model_name="location", name="caution_mode_restitution",
            field=models.CharField(choices=[('ESPECES', 'Espèces (caisse)'), ('VIREMENT', 'Virement bancaire'), ('CARTE', 'Carte bancaire / Bancontact'), ('CHEQUE', 'Chèque'), ('AUTRE', 'Autre (banque)')], default="VIREMENT", max_length=10, verbose_name="Restitution par"),
        ),
        migrations.AddField(
            model_name="location", name="caution_motif",
            field=models.TextField(blank=True, default="", verbose_name="Motif de la retenue"),
        ),
        migrations.AddField(
            model_name="location", name="dommages_soumis_tva",
            field=models.BooleanField(default=False, verbose_name="Réparations soumises à la TVA",
                                      help_text="Non coché : indemnité de dommages hors champ de la TVA (à valider par le comptable)."),
        ),
        migrations.CreateModel(
            name="DommageLocation",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("date_constat", models.DateField(verbose_name="Constaté le")),
                ("categorie", models.CharField(choices=[("CARROSSERIE", "Carrosserie"), ("MECANIQUE", "Mécanique / moteur / boîte"),
                                                        ("PNEUS_JANTES", "Pneus et jantes"), ("FREINS", "Freins"),
                                                        ("INTERIEUR", "Intérieur"), ("VITRAGE", "Vitrage / éclairage"),
                                                        ("IMMOBILISATION", "Immobilisation du véhicule"), ("AUTRE", "Autre")],
                                               default="CARROSSERIE", max_length=15, verbose_name="Catégorie")),
                ("description", models.CharField(max_length=255, verbose_name="Description")),
                ("montant_pieces", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10,
                                                       validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                                       verbose_name="Pièces TVAC (€)")),
                ("montant_main_oeuvre", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10,
                                                            validators=[django.core.validators.MinValueValidator(Decimal("0"))],
                                                            verbose_name="Main-d'œuvre TVAC (€)")),
                ("reference_devis", models.CharField(blank=True, max_length=100, verbose_name="Devis / facture de réparation")),
                ("photo", models.ImageField(blank=True, null=True, upload_to="locations/dommages/%Y/%m/", verbose_name="Photo")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("location", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="dommages",
                                               to="voiture_location.location", verbose_name="Location")),
            ],
            options={"verbose_name": "Dommage de location", "verbose_name_plural": "Dommages de location",
                      "ordering": ["date_constat", "created_at"]},
        ),
    ]
