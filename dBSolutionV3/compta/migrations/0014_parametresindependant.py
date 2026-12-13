from decimal import Decimal

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("societe", "0016_societe_statut"),
        ("compta", "0013_mouvement_import_banque"),
    ]

    operations = [
        migrations.CreateModel(
            name="ParametresIndependant",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("annee", models.PositiveSmallIntegerField(verbose_name="Année de revenus")),
                ("debut_activite", models.DateField(blank=True, null=True, verbose_name="Début de l'activité d'indépendant")),
                ("revenu_reference", models.DecimalField(blank=True, decimal_places=2, help_text="Montant non réévalué, tel que l'avertissement-extrait de rôle de l'année N-3 l'indique. Vide : bénéfice de l'année N-3 tiré de l'application.", max_digits=12, null=True, verbose_name="Revenu professionnel net imposable de l'année N-3")),
                ("base_provisoire_volontaire", models.DecimalField(blank=True, decimal_places=2, help_text="Débutant : vide = revenu minimum légal.", max_digits=12, null=True, verbose_name="Revenu estimé pour les cotisations provisoires (débutant)")),
                ("cotisations_payees", models.DecimalField(blank=True, decimal_places=2, help_text="Vide : cotisations provisoires estimées. Comprend les régularisations d'années antérieures payées dans l'année.", max_digits=12, null=True, verbose_name="Cotisations sociales réellement payées dans l'année (frais compris)")),
                ("frais_gestion", models.DecimalField(blank=True, decimal_places=2, help_text="Taux de votre caisse (de 3,05 % à 4,25 % selon la caisse).", max_digits=4, null=True, verbose_name="Frais de gestion de la caisse d'assurances sociales (%)")),
                ("plci", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Prime PLCI payée")),
                ("plci_sociale", models.BooleanField(default=False, verbose_name="PLCI sociale (avec volet solidarité)")),
                ("taux_communal", models.DecimalField(blank=True, decimal_places=2, help_text="Taux de votre commune de domicile au 1er janvier de l'exercice d'imposition.", max_digits=4, null=True, verbose_name="Taxe additionnelle communale (%)")),
                ("va1", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Versement anticipé 1")),
                ("va2", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Versement anticipé 2")),
                ("va3", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Versement anticipé 3")),
                ("va4", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Versement anticipé 4")),
                ("va5", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=10, verbose_name="Versement anticipé 5")),
                ("situation", models.CharField(choices=[("isole", "Isolé"), ("couple", "Marié ou cohabitant légal")], default="isole", max_length=6, verbose_name="Situation familiale")),
                ("conjoint_revenus", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=12, verbose_name="Revenus professionnels nets imposables du conjoint")),
                ("conjoints_66_ans", models.BooleanField(default=False, verbose_name="Les deux conjoints ont 66 ans au 1er janvier de l'exercice")),
                ("enfants", models.PositiveSmallIntegerField(default=0, verbose_name="Enfants à charge")),
                ("autres_revenus", models.DecimalField(decimal_places=2, default=Decimal("0"), help_text="Par exemple une rémunération de salarié, nette imposable.", max_digits=12, verbose_name="Autres revenus professionnels nets imposables")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Mis à jour le")),
                ("societe", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="parametres_independant", to="societe.societe")),
            ],
            options={
                "verbose_name": "Paramètres de l'indépendant",
                "verbose_name_plural": "Paramètres de l'indépendant",
                "constraints": [models.UniqueConstraint(fields=("societe", "annee"), name="parametres_independant_unique")],
            },
        ),
    ]
