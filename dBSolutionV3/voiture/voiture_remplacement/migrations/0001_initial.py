import uuid
from decimal import Decimal

import django.core.validators
import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    """Véhicules de remplacement : contrat, état, durée, caution, prix gratuit / forfait / au kilomètre."""

    initial = True

    dependencies = [
        ("societe", "0016_societe_statut"),
        ("voiture_exemplaire", "0052_alter_voitureexemplaire_type_utilisation"),
        ("client_particulier", "0012_alter_clientparticulier_adresse"),
        ("societe_cliente", "0011_taux_tva_defaut_pays_tenant"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ContratRemplacement",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("numero", models.CharField(blank=True, editable=False, max_length=30, verbose_name="Numéro du contrat")),
                ("statut", models.CharField(choices=[("EN_COURS", "En cours"), ("CLOTURE", "Clôturé (véhicule rendu)"), ("ANNULE", "Annulé")], default="EN_COURS", max_length=10, verbose_name="Statut")),
                ("conducteur", models.CharField(blank=True, help_text="Vide : le client lui-même.", max_length=120, verbose_name="Conducteur")),
                ("numero_permis", models.CharField(blank=True, max_length=40, verbose_name="Numéro de permis de conduire")),
                ("vehicule_client", models.CharField(blank=True, help_text="Ex. : immatriculation, marque et modèle.", max_length=120, verbose_name="Véhicule du client (en réparation)")),
                ("motif", models.CharField(blank=True, help_text="Ex. : entretien, réparation, carrosserie.", max_length=255, verbose_name="Motif")),
                ("date_depart", models.DateTimeField(default=django.utils.timezone.now, verbose_name="Départ")),
                ("date_retour_prevue", models.DateTimeField(blank=True, null=True, verbose_name="Retour prévu")),
                ("date_retour", models.DateTimeField(blank=True, null=True, verbose_name="Retour effectif")),
                ("km_depart", models.PositiveIntegerField(verbose_name="Kilométrage au départ")),
                ("km_retour", models.PositiveIntegerField(blank=True, null=True, verbose_name="Kilométrage au retour")),
                ("carburant_depart", models.PositiveSmallIntegerField(choices=[(i, f"{i}/8") for i in range(9)], default=8, verbose_name="Carburant / batterie au départ")),
                ("carburant_retour", models.PositiveSmallIntegerField(blank=True, choices=[(i, f"{i}/8") for i in range(9)], null=True, verbose_name="Carburant / batterie au retour")),
                ("etat_depart", models.TextField(blank=True, help_text="Rayures, bosses, propreté, accessoires présents…", verbose_name="État au départ")),
                ("etat_retour", models.TextField(blank=True, verbose_name="État au retour")),
                ("dommages", models.TextField(blank=True, verbose_name="Dommages constatés au retour")),
                ("frais_dommages_tvac", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0.00"))], verbose_name="Frais de dommages TVAC (€)")),
                ("tarification", models.CharField(choices=[("GRATUIT", "Gratuit"), ("FORFAIT", "Prix fixe (forfait)"), ("KILOMETRE", "Au kilomètre")], default="GRATUIT", max_length=10, verbose_name="Prix")),
                ("prix_forfait_tvac", models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, validators=[django.core.validators.MinValueValidator(Decimal("0.00"))], verbose_name="Prix fixe TVAC (€)")),
                ("prix_km_tvac", models.DecimalField(blank=True, decimal_places=3, max_digits=8, null=True, validators=[django.core.validators.MinValueValidator(Decimal("0.00"))], verbose_name="Prix par kilomètre TVAC (€)")),
                ("km_inclus", models.PositiveIntegerField(default=0, help_text="Au kilomètre : kilomètres non facturés.", verbose_name="Kilomètres gratuits inclus")),
                ("caution_montant", models.DecimalField(decimal_places=2, default=Decimal("0.00"), help_text="0 : pas de caution.", max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0.00"))], verbose_name="Caution (€)")),
                ("caution_mode", models.CharField(choices=[("ESPECES", "Espèces (caisse)"), ("VIREMENT", "Virement bancaire"), ("CARTE", "Carte bancaire / Bancontact"), ("CHEQUE", "Chèque"), ("AUTRE", "Autre (banque)")], default="CARTE", max_length=10, verbose_name="Caution payée par")),
                ("caution_date", models.DateField(blank=True, null=True, verbose_name="Caution reçue le")),
                ("caution_retenue", models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal("0.00"))], verbose_name="Montant retenu sur la caution (€)")),
                ("caution_restituee_le", models.DateField(blank=True, null=True, verbose_name="Caution restituée le")),
                ("conditions", models.TextField(blank=True, verbose_name="Conditions du contrat")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("client_particulier", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="contrats_remplacement", to="client_particulier.clientparticulier", verbose_name="Client particulier")),
                ("cree_par", models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="contrats_remplacement_crees", to=settings.AUTH_USER_MODEL)),
                ("societe", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="contrats_remplacement", to="societe.societe")),
                ("societe_cliente", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="contrats_remplacement", to="societe_cliente.societecliente", verbose_name="Société cliente")),
                ("vehicule", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="contrats_remplacement", to="voiture_exemplaire.voitureexemplaire", verbose_name="Véhicule de remplacement")),
            ],
            options={"verbose_name": "Contrat de véhicule de remplacement",
                     "verbose_name_plural": "Contrats de véhicule de remplacement", "ordering": ["-date_depart"]},
        ),
    ]
