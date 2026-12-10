# Paie France, Royaume-Uni et États-Unis (moteurs nationaux) – 10/12/2026

import django.core.validators
from decimal import Decimal
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('utilisateurs', '0022_utilisateur_est_instructeur'),
    ]

    operations = [
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_cadre',
            field=models.BooleanField(default=False, verbose_name='Cadre (AGIRC-ARRCO, APEC, prévoyance 1,50 %)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_effectif',
            field=models.CharField(choices=[('moins_11', 'Moins de 11 salariés'), ('11_49', '11 à 49 salariés'), ('50_et_plus', '50 salariés et plus')], default='moins_11', help_text='FNAL, formation professionnelle, versement mobilité et coefficient de la RGDU.', max_length=12, verbose_name="Effectif de l'entreprise"),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_taux_at',
            field=models.DecimalField(decimal_places=2, default=Decimal('2.00'), help_text='Taux notifié par la CARSAT sur net-entreprises.fr.', max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Taux accidents du travail (AT/MP, %)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_taux_pas',
            field=models.DecimalField(blank=True, decimal_places=2, help_text='Taux personnalisé transmis par la DGFiP (retour DSN). Vide : grille du taux neutre.', max_digits=5, null=True, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(60)], verbose_name='Taux de prélèvement à la source (%)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_taux_versement_mobilite',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Versement mobilité (%, 11 salariés et plus)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_mutuelle_salarie',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=8, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Complémentaire santé – part salariale (mensuelle)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_mutuelle_employeur',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=8, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Complémentaire santé – part patronale (au moins 50 %)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_alsace_moselle',
            field=models.BooleanField(default=False, verbose_name='Établissement en Alsace-Moselle'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='fr_rgdu',
            field=models.BooleanField(default=True, help_text="Allègement des cotisations patronales jusqu'à 3 SMIC.", verbose_name='Appliquer la réduction générale (RGDU)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_tax_code',
            field=models.CharField(default='1257L', help_text='Code fourni par HMRC : 1257L, BR, D0, D1, NT, 0T, K…, préfixe S (Écosse) ou C (pays de Galles).', max_length=12, verbose_name='Tax code'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_categorie_ni',
            field=models.CharField(choices=[('A', 'A – standard'), ('M', "M – moins de 21 ans (employeur 0 % jusqu'à l'UST)"), ('H', "H – apprenti de moins de 25 ans (employeur 0 % jusqu'à l'UST)"), ('C', "C – âge de la pension d'État atteint (pas de NI salarié)"), ('X', 'X – non soumis (moins de 16 ans)')], default='A', max_length=1, verbose_name='Catégorie National Insurance'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_plan_pret',
            field=models.CharField(blank=True, choices=[('', 'Aucun'), ('1', 'Plan 1'), ('2', 'Plan 2'), ('4', 'Plan 4 (Écosse)'), ('5', 'Plan 5')], default='', max_length=1, verbose_name='Prêt étudiant (student loan)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_pret_postgrad',
            field=models.BooleanField(default=False, verbose_name='Prêt postgraduate (6 %)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_pension_salarie',
            field=models.DecimalField(decimal_places=2, default=Decimal('5.00'), max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Pension – cotisation salarié (%)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_pension_employeur',
            field=models.DecimalField(decimal_places=2, default=Decimal('3.00'), help_text='Auto-enrolment : minimum 3 % employeur et 8 % au total sur les qualifying earnings.', max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Pension – cotisation employeur (%)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_pension_mode',
            field=models.CharField(choices=[('net_pay', 'Net pay arrangement (déduite avant impôt)'), ('ras', 'Relief at source (déduite après impôt, 80 %)')], default='net_pay', max_length=8, verbose_name='Mode de la pension'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_pension_sur_total',
            field=models.BooleanField(default=False, help_text='Sinon : sur les qualifying earnings (de 6 240 à 50 270 £ par an).', verbose_name='Pension calculée sur tout le salaire'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='gb_taux_bik_voiture',
            field=models.DecimalField(blank=True, decimal_places=2, help_text='Pourcentage selon le CO2 (P11D). Vide : 4 % électrique, 37 % thermique.', max_digits=5, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Voiture : appropriate percentage (%)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_statut_w4',
            field=models.CharField(choices=[('single', 'Single ou Married filing separately'), ('married', 'Married filing jointly'), ('head', 'Head of household')], default='single', max_length=8, verbose_name='Statut fiscal (Form W-4, Step 1c)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_w4_step2',
            field=models.BooleanField(default=False, verbose_name='Form W-4 Step 2 coché (plusieurs emplois / conjoint actif)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_w4_credits',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Step 3 : crédits pour personnes à charge (annuel)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_w4_autres_revenus',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Step 4a : autres revenus (annuel)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_w4_deductions',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Step 4b : déductions (annuel)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_retenue_supplementaire',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Step 4c : retenue supplémentaire (par paie)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_taux_401k',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=5, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(100)], verbose_name='401(k) – cotisation salarié (%, pré-impôt)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_taux_abondement_401k',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=5, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(100)], verbose_name='401(k) – abondement employeur (%)'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_taux_impot_etat',
            field=models.DecimalField(blank=True, decimal_places=2, help_text="Taux effectif de retenue de l'État. Vide : 0 % (ex. Texas, Floride, Nevada, Washington).", max_digits=5, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name="Retenue d'impôt de l'État (%)"),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_taux_suta',
            field=models.DecimalField(decimal_places=2, default=Decimal('2.70'), max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name="SUTA – taux de chômage de l'État (%)"),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='us_plafond_suta',
            field=models.DecimalField(decimal_places=2, default=Decimal('7000'), max_digits=10, validators=[django.core.validators.MinValueValidator(0)], verbose_name='SUTA – plafond annuel par salarié'),
        ),
        migrations.AddField(
            model_name='paieutilisateur',
            name='montant_autres_impots',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name="Autres retenues fiscales (impôt d'État, prêt étudiant)"),
        ),
        migrations.AlterField(
            model_name='paieutilisateur',
            name='de_detail_cotisations',
            field=models.JSONField(blank=True, editable=False, null=True, verbose_name='Détail du calcul national'),
        ),
    ]
