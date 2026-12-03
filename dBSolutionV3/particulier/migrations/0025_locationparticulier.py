import uuid

import django.core.validators
import django.db.models.deletion
from decimal import Decimal
from django.db import migrations, models

NIVEAUX = [("plein", "Plein / 100 %"), ("3/4", "¾"), ("1/2", "½"), ("1/4", "¼"), ("reserve", "Réserve")]
MIN0 = [django.core.validators.MinValueValidator(0)]
ZERO = Decimal("0.00")


class Migration(migrations.Migration):

    dependencies = [
        ("particulier", "0024_prevision_entretien"),
    ]

    operations = [
        migrations.CreateModel(
            name="LocationParticulier",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("numero", models.CharField(blank=True, max_length=30, verbose_name="Numéro du contrat")),
                ("statut", models.CharField(choices=[("brouillon", "Brouillon"), ("en_cours", "En cours (véhicule remis)"),
                                                     ("terminee", "Terminée (véhicule rendu)"), ("annulee", "Annulée")],
                                            default="brouillon", editable=False, max_length=10, verbose_name="Statut")),
                ("loueur_nom", models.CharField(blank=True, max_length=255, verbose_name="Nom du loueur")),
                ("loueur_adresse", models.TextField(blank=True, verbose_name="Adresse du loueur")),
                ("loueur_telephone", models.CharField(blank=True, max_length=30, verbose_name="Téléphone du loueur")),
                ("loueur_email", models.EmailField(blank=True, max_length=254, verbose_name="Email du loueur")),
                ("locataire_nom", models.CharField(blank=True, max_length=255, verbose_name="Nom et prénom du locataire")),
                ("locataire_adresse", models.TextField(blank=True, verbose_name="Adresse du locataire")),
                ("locataire_date_naissance", models.DateField(blank=True, null=True, verbose_name="Date de naissance du locataire")),
                ("locataire_telephone", models.CharField(blank=True, max_length=30, verbose_name="Téléphone du locataire")),
                ("locataire_email", models.EmailField(blank=True, max_length=254, verbose_name="Email du locataire")),
                ("locataire_piece_identite", models.CharField(blank=True, max_length=80, verbose_name="Pièce d'identité (type et numéro)")),
                ("locataire_permis_numero", models.CharField(blank=True, max_length=40, verbose_name="N° du permis de conduire")),
                ("locataire_permis_date", models.DateField(blank=True, null=True, verbose_name="Permis délivré le")),
                ("locataire_permis_pays", models.CharField(blank=True, max_length=2, verbose_name="Pays du permis")),
                ("conducteurs_additionnels", models.TextField(blank=True, verbose_name="Conducteurs additionnels (nom, n° de permis)")),
                ("date_debut", models.DateTimeField(blank=True, null=True, verbose_name="Début de la location")),
                ("date_fin", models.DateTimeField(blank=True, null=True, verbose_name="Fin de la location")),
                ("lieu_depart", models.CharField(blank=True, max_length=255, verbose_name="Lieu de remise du véhicule")),
                ("lieu_retour", models.CharField(blank=True, max_length=255, verbose_name="Lieu de restitution")),
                ("tarif", models.CharField(choices=[("jour", "Prix par jour"), ("forfait", "Forfait pour toute la location")],
                                           default="jour", max_length=8, verbose_name="Tarif")),
                ("prix", models.DecimalField(decimal_places=2, default=ZERO, max_digits=10, validators=MIN0, verbose_name="Prix de la location")),
                ("km_inclus", models.PositiveIntegerField(default=0, help_text="Pour toute la location ; 0 : kilométrage illimité.",
                                                          verbose_name="Kilomètres inclus")),
                ("prix_km_supplementaire", models.DecimalField(decimal_places=3, default=ZERO, max_digits=6, validators=MIN0,
                                                               verbose_name="Prix du km supplémentaire")),
                ("regle_carburant", models.CharField(choices=[("meme_niveau", "Rendu au même niveau"), ("plein_plein", "Pris plein, rendu plein"),
                                                              ("inclus", "Carburant / recharge inclus dans le prix")],
                                                     default="meme_niveau", max_length=12, verbose_name="Carburant / recharge")),
                ("mode_paiement", models.CharField(choices=[("virement", "Virement"), ("especes", "Espèces"), ("autre", "Autre")],
                                                   default="virement", max_length=10, verbose_name="Paiement de la location")),
                ("caution", models.DecimalField(decimal_places=2, default=ZERO, max_digits=10, validators=MIN0, verbose_name="Caution")),
                ("caution_mode", models.CharField(choices=[("virement", "Virement"), ("especes", "Espèces"), ("aucune", "Pas de caution")],
                                                  default="virement", max_length=10, verbose_name="Caution versée par")),
                ("assurance_assureur", models.CharField(blank=True, max_length=120, verbose_name="Assureur du véhicule")),
                ("assurance_police", models.CharField(blank=True, max_length=60, verbose_name="N° de police")),
                ("franchise", models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, validators=MIN0,
                                                  verbose_name="Franchise en cas de sinistre")),
                ("assurance_location_autorisee", models.BooleanField(
                    default=False, help_text="À vérifier avec l'assureur : beaucoup de contrats excluent la location entre particuliers.",
                    verbose_name="Mon assurance couvre la location à un tiers")),
                ("km_depart", models.PositiveIntegerField(blank=True, null=True, verbose_name="Kilométrage au départ")),
                ("niveau_depart", models.CharField(choices=NIVEAUX, default="plein", max_length=8, verbose_name="Carburant / batterie au départ")),
                ("etat_depart", models.TextField(blank=True, verbose_name="État du véhicule au départ")),
                ("dommages_depart", models.TextField(blank=True, verbose_name="Dommages existants au départ (rayures, chocs…)")),
                ("nombre_cles", models.PositiveSmallIntegerField(default=1, verbose_name="Nombre de clés remises")),
                ("doc_immatriculation", models.BooleanField(default=True, verbose_name="Certificat d'immatriculation remis")),
                ("doc_assurance", models.BooleanField(default=True, verbose_name="Certificat d'assurance (carte verte) remis")),
                ("doc_constat", models.BooleanField(default=True, verbose_name="Constat amiable remis")),
                ("date_retour_effective", models.DateTimeField(blank=True, null=True, verbose_name="Retour effectif")),
                ("km_retour", models.PositiveIntegerField(blank=True, null=True, verbose_name="Kilométrage au retour")),
                ("niveau_retour", models.CharField(blank=True, choices=NIVEAUX, max_length=8, verbose_name="Carburant / batterie au retour")),
                ("etat_retour", models.TextField(blank=True, verbose_name="État du véhicule au retour")),
                ("dommages_retour", models.TextField(blank=True, verbose_name="Nouveaux dommages au retour")),
                ("frais_supplementaires", models.DecimalField(decimal_places=2, default=ZERO, max_digits=10, validators=MIN0,
                                                              verbose_name="Frais supplémentaires (carburant, nettoyage, retard…)")),
                ("retenue_caution", models.DecimalField(decimal_places=2, default=ZERO, max_digits=10, validators=MIN0,
                                                        verbose_name="Retenue sur la caution")),
                ("conditions_generales", models.TextField(blank=True, verbose_name="Conditions générales de location")),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("vehicule", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="locations",
                                               to="particulier.vehicule")),
            ],
            options={
                "verbose_name": "Location entre particuliers",
                "verbose_name_plural": "Locations entre particuliers",
                "ordering": ["-date_debut", "-created_at"],
            },
        ),
    ]
