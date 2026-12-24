# Commande de véhicule neuf (espace Direction) : simulation, commande passée, livraison, acompte.

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("fournisseur", "0001_initial"),
        ("investissements", "0002_investissement_societe"),
        ("societe", "0002_alter_societe_adresse"),
        ("voiture_modele", "0019_voituremodele_co2_norme"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="CommandeVehicule",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "statut",
                    models.CharField(
                        choices=[
                            ("SIMULATION", "Simulation"),
                            ("COMMANDEE", "Commande passée"),
                            ("LIVREE", "Véhicule livré"),
                            ("ANNULEE", "Annulée"),
                        ],
                        default="SIMULATION",
                        max_length=12,
                        verbose_name="Statut",
                    ),
                ),
                ("marque", models.CharField(max_length=100, verbose_name="Marque")),
                ("modele", models.CharField(max_length=100, verbose_name="Modèle")),
                (
                    "generation",
                    models.CharField(
                        blank=True, max_length=100, verbose_name="Génération"
                    ),
                ),
                (
                    "variante_libelle",
                    models.CharField(
                        blank=True, max_length=150, verbose_name="Variante / finition"
                    ),
                ),
                (
                    "moteur",
                    models.CharField(blank=True, max_length=100, verbose_name="Moteur"),
                ),
                (
                    "puissance_ch",
                    models.PositiveSmallIntegerField(
                        blank=True, null=True, verbose_name="Puissance (ch)"
                    ),
                ),
                (
                    "energie",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("ESSENCE", "Essence"),
                            ("DIESEL", "Diesel"),
                            ("HYBRIDE", "Hybride"),
                            ("HYBRIDE_RECHARGEABLE", "Hybride rechargeable"),
                            ("ELECTRIQUE", "Électrique"),
                            ("GPL", "GPL / CNG"),
                            ("AUTRE", "Autre"),
                        ],
                        max_length=22,
                        verbose_name="Énergie",
                    ),
                ),
                (
                    "boite",
                    models.CharField(
                        blank=True,
                        choices=[
                            ("MANUELLE", "Manuelle"),
                            ("AUTOMATIQUE", "Automatique"),
                            ("DOUBLE_EMBRAYAGE", "Double embrayage"),
                            ("ROBOTISEE", "Robotisée"),
                            ("CVT", "Variation continue (CVT)"),
                            ("REDUCTEUR", "Réducteur (électrique)"),
                        ],
                        max_length=18,
                        verbose_name="Boîte de vitesses",
                    ),
                ),
                (
                    "couleur",
                    models.CharField(
                        blank=True, max_length=100, verbose_name="Couleur extérieure"
                    ),
                ),
                (
                    "code_couleur",
                    models.CharField(
                        blank=True, max_length=30, verbose_name="Code couleur"
                    ),
                ),
                (
                    "interieur",
                    models.CharField(
                        blank=True,
                        max_length=100,
                        verbose_name="Intérieur (sellerie, couleur)",
                    ),
                ),
                (
                    "options",
                    models.JSONField(blank=True, default=list, verbose_name="Options"),
                ),
                (
                    "prix_base",
                    models.DecimalField(
                        decimal_places=2, max_digits=12, verbose_name="Prix de base TTC"
                    ),
                ),
                (
                    "remise",
                    models.DecimalField(
                        decimal_places=2,
                        default=0,
                        max_digits=12,
                        verbose_name="Remise",
                    ),
                ),
                (
                    "frais",
                    models.DecimalField(
                        decimal_places=2,
                        default=0,
                        max_digits=12,
                        verbose_name="Frais (livraison, immatriculation…)",
                    ),
                ),
                (
                    "prix_total",
                    models.DecimalField(
                        decimal_places=2,
                        default=0,
                        editable=False,
                        max_digits=12,
                        verbose_name="Prix total TTC",
                    ),
                ),
                (
                    "vendeur",
                    models.CharField(
                        blank=True, max_length=150, verbose_name="Concession / vendeur"
                    ),
                ),
                (
                    "numero_commande",
                    models.CharField(
                        blank=True, max_length=60, verbose_name="Numéro de commande"
                    ),
                ),
                (
                    "date_commande",
                    models.DateField(
                        blank=True, null=True, verbose_name="Date de la commande"
                    ),
                ),
                (
                    "date_livraison_prevue",
                    models.DateField(
                        blank=True, null=True, verbose_name="Livraison prévue"
                    ),
                ),
                (
                    "date_livraison",
                    models.DateField(
                        blank=True, null=True, verbose_name="Date de livraison"
                    ),
                ),
                (
                    "acompte",
                    models.DecimalField(
                        decimal_places=2,
                        default=0,
                        max_digits=12,
                        verbose_name="Acompte versé",
                    ),
                ),
                (
                    "date_acompte",
                    models.DateField(
                        blank=True, null=True, verbose_name="Date de l'acompte"
                    ),
                ),
                ("remarques", models.TextField(blank=True, verbose_name="Remarques")),
                (
                    "created_at",
                    models.DateTimeField(auto_now_add=True, verbose_name="Créé le"),
                ),
                (
                    "updated_at",
                    models.DateTimeField(auto_now=True, verbose_name="Mis à jour le"),
                ),
            ],
            options={
                "verbose_name": "Commande de véhicule",
                "verbose_name_plural": "Commandes de véhicules",
                "ordering": ["-created_at"],
            },
        ),
        migrations.AddField(
            model_name="commandevehicule",
            name="cree_par",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="commandes_vehicules",
                to=settings.AUTH_USER_MODEL,
                verbose_name="Créé par",
            ),
        ),
        migrations.AddField(
            model_name="commandevehicule",
            name="fournisseur",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="commandes_vehicules",
                to="fournisseur.fournisseur",
                verbose_name="Fournisseur",
            ),
        ),
        migrations.AddField(
            model_name="commandevehicule",
            name="societe",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="commandes_vehicules",
                to="societe.societe",
            ),
        ),
        migrations.AddField(
            model_name="commandevehicule",
            name="variante",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="commandes",
                to="voiture_modele.voituremodele",
                verbose_name="Variante du référentiel",
            ),
        ),
    ]
