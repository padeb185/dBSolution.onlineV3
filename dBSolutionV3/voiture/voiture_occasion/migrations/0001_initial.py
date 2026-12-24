# Module « Véhicules d'occasion » (achat-revente) – 24/12/2026

import datetime
import django.core.validators
import django.db.models.deletion
import uuid
from decimal import Decimal
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("societe", "0016_societe_statut"),
        ("voiture_exemplaire", "0052_alter_voitureexemplaire_type_utilisation"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="VehiculeOccasion",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("statut", models.CharField(choices=[("PREPARATION", "En préparation"), ("EN_VENTE", "En vente"), ("RESERVE", "Réservé"), ("RETIRE", "Retiré de la vente")], default="PREPARATION", max_length=12, verbose_name="Statut")),
                ("origine", models.CharField(choices=[("PARTICULIER", "Achat à un particulier"), ("PROFESSIONNEL", "Achat à un professionnel"), ("REPRISE", "Reprise d'un client"), ("FLOTTE", "Véhicule de la flotte"), ("AUTRE", "Autre")], default="PARTICULIER", max_length=15, verbose_name="Origine")),
                ("date_entree", models.DateField(default=datetime.date.today, verbose_name="Entrée en stock")),
                ("prix_affiche", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(Decimal("0"))], verbose_name="Prix de vente affiché (TVA comprise)")),
                ("regime_tva_prevu", models.CharField(choices=[("NORMAL", "Régime normal (TVA sur le prix de vente)"), ("MARGE", "Régime de la marge (biens d'occasion)"), ("EXONERE", "Sans TVA (exonéré, intracommunautaire, export)")], default="MARGE", max_length=10, verbose_name="Régime de TVA prévu")),
                ("garantie_duree", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Garantie proposée")),
                ("garantie_unite", models.CharField(choices=[("MOIS", "mois"), ("ANS", "an(s)")], default="MOIS", max_length=5, verbose_name="Unité de la garantie")),
                ("garantie_mois", models.PositiveSmallIntegerField(blank=True, editable=False, null=True, verbose_name="Garantie (mois)")),
                ("garantie_provision", models.DecimalField(decimal_places=2, default=Decimal("0.00"), help_text="Coût attendu des réparations sous garantie : déduit du profit prévu.", max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0"))], verbose_name="Provision pour garantie (HTVA)")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("exemplaire", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="occasion", to="voiture_exemplaire.voitureexemplaire", verbose_name="Véhicule")),
                ("societe", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="vehicules_occasion", to="societe.societe")),
                ("vendeur", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="vehicules_occasion", to=settings.AUTH_USER_MODEL, verbose_name="Vendeur")),
            ],
            options={
                "verbose_name": "Véhicule d'occasion",
                "verbose_name_plural": "Véhicules d'occasion",
                "ordering": ["-date_entree", "-created_at"],
            },
        ),
        migrations.CreateModel(
            name="FraisOccasion",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("date", models.DateField(default=datetime.date.today, verbose_name="Date")),
                ("type_frais", models.CharField(choices=[("TRANSPORT", "Transport / convoyage"), ("CONTROLE", "Contrôle technique"), ("NETTOYAGE", "Nettoyage / préparation esthétique"), ("ANNONCE", "Annonce / publicité"), ("ADMINISTRATIF", "Frais administratifs (documents, Car-Pass, plaques)"), ("EXPERTISE", "Expertise"), ("AUTRE", "Autre")], default="AUTRE", max_length=15, verbose_name="Type")),
                ("libelle", models.CharField(blank=True, max_length=120, verbose_name="Libellé")),
                ("montant_htva", models.DecimalField(decimal_places=2, max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0"))], verbose_name="Montant HTVA")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("occasion", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="frais", to="voiture_occasion.vehiculeoccasion")),
            ],
            options={
                "verbose_name": "Frais de préparation",
                "verbose_name_plural": "Frais de préparation",
                "ordering": ["date", "created_at"],
            },
        ),
    ]
