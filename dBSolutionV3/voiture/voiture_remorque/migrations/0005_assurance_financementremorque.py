import uuid
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
from django.db import migrations, models

import core.pays


class Migration(migrations.Migration):

    dependencies = [
        ("voiture_remorque", "0004_remorque_subdivision_plaque"),
        ("compta", "0016_immobilisation_reprise"),
        ("fournisseur", "0013_fournisseur_garage_officiel"),
    ]

    operations = [
        migrations.AddField(
            model_name="remorque",
            name="prime_assurance",
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True,
                                      validators=[django.core.validators.MinValueValidator(0)],
                                      verbose_name="Prime d'assurance annuelle TVAC"),
        ),
        migrations.AddField(
            model_name="remorque",
            name="echeance_assurance",
            field=models.DateField(blank=True, null=True, verbose_name="Échéance de l'assurance"),
        ),
        migrations.CreateModel(
            name="FinancementRemorque",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("origine", models.CharField(choices=[("neuve", "Nouvelle acquisition"), ("existante", "Remorque déjà en possession (reprise)")], default="neuve", max_length=10, verbose_name="Origine")),
                ("mode", models.CharField(choices=[("achat", "Achat comptant"), ("credit", "Achat financé par crédit"), ("leasing", "Leasing financier (location-financement)"), ("renting", "Renting / leasing opérationnel")], default="achat", max_length=10, verbose_name="Mode de financement")),
                ("organisme", models.CharField(blank=True, max_length=120, verbose_name="Banque / société de leasing")),
                ("contrat", models.CharField(blank=True, max_length=100, verbose_name="Référence de la facture / du contrat")),
                ("date_debut", models.DateField(verbose_name="Date d'achat / de début du contrat")),
                ("valeur_htva", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Valeur d'achat HTVA")),
                ("taux_tva", models.DecimalField(decimal_places=2, default=core.pays.taux_tva_defaut, max_digits=5, verbose_name="Taux de TVA (%)")),
                ("tva_deductible", models.DecimalField(decimal_places=2, default=Decimal("100"), max_digits=5, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(100)], verbose_name="TVA déductible (%)")),
                ("apport", models.DecimalField(decimal_places=2, default=0, max_digits=12, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Apport / acompte / premier loyer majoré")),
                ("duree_mois", models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Durée du contrat (mois)")),
                ("taux_interet", models.DecimalField(decimal_places=3, default=0, max_digits=6, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Taux d'intérêt annuel (%)")),
                ("mensualite_htva", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Mensualité / loyer mensuel")),
                ("valeur_residuelle", models.DecimalField(decimal_places=2, default=0, max_digits=12, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Option d'achat (leasing) HTVA")),
                ("duree_amortissement_annees", models.PositiveSmallIntegerField(default=5, verbose_name="Durée d'amortissement (années)")),
                ("valeur_residuelle_amortissement", models.DecimalField(decimal_places=2, default=0, max_digits=12, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Valeur résiduelle")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("compte_paiement", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="financements_remorques", to="compta.comptetresorerie", verbose_name="Payé depuis le compte")),
                ("fournisseur", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="financements_remorques", to="fournisseur.fournisseur", verbose_name="Fournisseur")),
                ("immobilisation", models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="financements_remorques", to="compta.immobilisation")),
                ("remorque", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="financement", to="voiture_remorque.remorque", verbose_name="Remorque")),
            ],
            options={"verbose_name": "Financement de remorque", "verbose_name_plural": "Financements de remorques"},
        ),
    ]
