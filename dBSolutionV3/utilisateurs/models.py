import base64
import re
import uuid
from decimal import Decimal
from io import BytesIO
import pyotp
import qrcode
from core.iban import normaliser_iban, validate_iban
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from rest_framework.exceptions import ValidationError
from adresse.models import Adresse
from societe.models import Societe
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError as DjangoValidationError




class UtilisateurManager(BaseUserManager):
    def validate_password(self, password):
        # Règles communes : 12 caractères, majuscule, minuscule, chiffre, caractère spécial
        from .mot_de_passe import erreurs_complexite
        if not password:
            raise ValidationError(_("Le mot de passe est obligatoire."))
        erreurs = erreurs_complexite(password)
        if erreurs:
            raise ValidationError(" ".join(str(e) for e in erreurs))

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'email est obligatoire")

        if password:
            self.validate_password(password)

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        # Récupère et supprime les FK pour éviter les erreurs d'initialisation
        societe = extra_fields.pop('societe', None)
        adresse = extra_fields.pop('adresse', None)

        if not societe:
            raise ValueError("La société est obligatoire pour un superutilisateur.")
        if not adresse:
            raise ValueError("L'adresse est obligatoire pour un superutilisateur.")
        if not extra_fields.get('date_naissance'):
            raise ValueError("La date de naissance est obligatoire.")

        if password:
            self.validate_password(password)


        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        user = self.model(
            email=self.normalize_email(email),
            societe=societe,
            adresse=adresse,
            **extra_fields
        )
        if password:
            user.set_password(password)
        user.save(using=self._db)
        return user


# Instructeurs (coachings de pilotage) : les rôles instructeur, plus la direction et les vendeurs
# qui ont l'option « Peut être instructeur ».
ROLES_INSTRUCTEUR = ("instructeur", "instructeur externe")
ROLES_OPTION_INSTRUCTEUR = ("direction", "vendeur")


def q_instructeurs(prefixe=""):
    """Filtre des utilisateurs pouvant donner un coaching (prefixe : ex. "instructeur__")."""
    return (models.Q(**{f"{prefixe}role__in": ROLES_INSTRUCTEUR})
            | models.Q(**{f"{prefixe}role__in": ROLES_OPTION_INSTRUCTEUR, f"{prefixe}est_instructeur": True}))


class Utilisateur(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


    ROLE_CHOICES = [
        ('apprentis', _('Apprenti')),
        ('mecanicien', _('Mécanicien')),
        ('magasinier', _('Magasinier')),
        ('carrossier', _('Carrossier')),
        ('chef_mecanicien', _('Chef Mécanicien')),
        ('chef_atelier', _("Chef d'atelier")),
        ('instructeur', _('Instructeur')),
        ('instructeur externe', _('Instructeur Externe')),
        ('vendeur', _('Vendeur')),
        ('comptable', _('Comptable')),
        ('direction', _('Direction')),
        ('chauffeur_vtc', _('Chauffeur VTC')),
        ('particulier', _('Particulier (application)')),
    ]

    role = models.CharField(
        max_length=30,
        choices=ROLE_CHOICES,
        default='apprentis',
        verbose_name=_("Rôle")
    )
    est_instructeur = models.BooleanField(
        default=False,
        verbose_name=_("Peut être instructeur"),
        help_text=_("Direction et vendeur : peut donner des coachings de pilotage "
                    "(choix de l'instructeur d'une location, planning des coachings)."),
    )
    # Unités d'affichage (pneus : charge en kg / lb, vitesse en km/h / mph, dimensions métriques / US)
    SYSTEME_MESURE_CHOICES = [
        ("", _("Automatique (selon le pays de la société)")),
        ("metrique", _("Métrique (km, kg, mm, bar, km/h)")),
        ("imperial", _("Impérial / US (miles, livres, pouces, psi, mph)")),
    ]
    systeme_mesure = models.CharField(
        max_length=8, choices=SYSTEME_MESURE_CHOICES, blank=True, default="",
        verbose_name=_("Système de mesure"),
        help_text=_("Automatique : impérial pour une société établie aux États-Unis ; vitesses en mph au Royaume-Uni."),
    )

    adresse = models.ForeignKey(
        Adresse,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='utilisateurs'
    )

    societe = models.ForeignKey(
        Societe,
        on_delete=models.PROTECT,
        related_name="utilisateurs",
        null=True,
        blank=True,
        to_field="id_societe"
    )

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField(null=True, blank=True)
    numero_registre_national = models.CharField(max_length=100, blank=True, null=True)
    numero_compte_bancaire = models.CharField(max_length=100, blank=True, null=True, validators=[validate_iban],
                                              verbose_name=_("IBAN"))

    email = models.EmailField(unique=True, blank=True, null=True)
    email_entreprise = models.EmailField(unique=True, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)


    schema_name = models.CharField(max_length=100, blank=True, null=True)



    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)

    # Blocage manuel par la direction ou un administrateur : connexion refusée et sessions en cours fermées.
    # Contrairement à la désactivation, le compte garde sa place dans la licence du tenant.
    bloque = models.BooleanField(default=False, verbose_name=_("Bloqué"))
    bloque_le = models.DateTimeField(null=True, blank=True, editable=False, verbose_name=_("Bloqué le"))
    bloque_par = models.ForeignKey("self", null=True, blank=True, editable=False, on_delete=models.SET_NULL,
                                   related_name="+", verbose_name=_("Bloqué par"))
    motif_blocage = models.CharField(max_length=255, blank=True, default="", verbose_name=_("Motif du blocage"))

    # TOTP
    totp_secret = models.CharField(max_length=50, blank=True, null=True, editable=False)
    totp_enabled = models.BooleanField(default=False)

    objects = UtilisateurManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom', 'prenom']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='utilisateurs_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='utilisateurs_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )
    salaire_brut_heure = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire brut / heure")
    )

    class Meta:
        app_label = 'utilisateurs'



    @property
    def peut_instruire(self):
        """Instructeur, ou direction / vendeur avec l'option « Peut être instructeur »."""
        return self.role in ROLES_INSTRUCTEUR or (self.role in ROLES_OPTION_INSTRUCTEUR and self.est_instructeur)

    def generate_totp_secret(self):
        """
        Génère un secret TOTP uniquement s'il n'existe pas encore.

        Retourne le secret afin de pouvoir l'utiliser immédiatement
        dans la vue d'activation.
        """
        if not self.totp_secret:
            self.totp_secret = pyotp.random_base32()

            self.save(
                update_fields=[
                    "totp_secret",
                    "updated_at",
                ]
            )

        return self.totp_secret

    def get_totp_uri(self):
        """
        Génère l'URI utilisée par Google Authenticator,
        Microsoft Authenticator, Authy, etc.
        """
        if not self.totp_secret:
            self.generate_totp_secret()

        issuer = (
            self.societe.nom
            if self.societe
            else "CarsCosts"
        )

        identifiant = (
                self.email
                or self.email_entreprise
                or str(self.pk)
        )

        return pyotp.TOTP(
            self.totp_secret
        ).provisioning_uri(
            name=identifiant,
            issuer_name=issuer,
        )

    def verify_totp(self, token):
        """
        Vérifie un code TOTP à six chiffres.

        valid_window=1 accepte un léger décalage temporel
        entre le serveur et le téléphone.
        """
        if not self.totp_secret or not token:
            return False

        token = str(token).strip().replace(" ", "")

        if not token.isdigit() or len(token) != 6:
            return False

        totp = pyotp.TOTP(self.totp_secret)

        return totp.verify(
            token,
            valid_window=1,
        )

    def generate_qr_code(self):
        """
        Génère le QR code TOTP au format base64.
        """
        totp_uri = self.get_totp_uri()

        qr = qrcode.make(totp_uri)

        buffer = BytesIO()
        qr.save(buffer, format="PNG")

        return base64.b64encode(
            buffer.getvalue()
        ).decode("utf-8")



    def enable_totp(self, token):
        """
        Vérifie le premier code saisi et active le TOTP.

        Retourne True si l'activation réussit.
        """
        if not self.verify_totp(token):
            return False

        if not self.totp_enabled:
            self.totp_enabled = True

            self.save(
                update_fields=[
                    "totp_enabled",
                    "updated_at",
                ]
            )

        return True

    def disable_totp(self):
        """
        Désactive complètement le TOTP et supprime l'ancien secret.
        """
        self.totp_enabled = False
        self.totp_secret = None

        self.save(
            update_fields=[
                "totp_enabled",
                "totp_secret",
                "updated_at",
            ]
        )

    def verify_totp(self, token):
        if not self.totp_secret:
            return False
        totp = pyotp.TOTP(self.totp_secret)
        return totp.verify(token, valid_window=1)

    def generate_qr_code(self):
        totp_uri = pyotp.TOTP(self.totp_secret).provisioning_uri(
            name=self.email,
            issuer_name=self.societe.name
        )
        qr = qrcode.make(totp_uri)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        qr_base64 = base64.b64encode(buffer.getvalue()).decode()
        return qr_base64

    def clean(self):
        super().clean()

        if not self.societe:
            return

        max_users = self.societe.max_utilisateurs

        if max_users is None:
            return

        utilisateurs_existants = Utilisateur.objects.filter(
            societe=self.societe
        )

        if self.pk:
            utilisateurs_existants = utilisateurs_existants.exclude(pk=self.pk)

        if utilisateurs_existants.count() >= max_users:
            raise DjangoValidationError({
                "societe": _(
                    "La limite maximale d'utilisateurs pour cette société est atteinte."
                )
            })

    def save(self, *args, **kwargs):
        # IBAN stocké sans espaces, en majuscules (affiché en groupes de 4 via |format_iban)
        if self.numero_compte_bancaire:
            self.numero_compte_bancaire = normaliser_iban(self.numero_compte_bancaire) or None
        super().save(*args, **kwargs)

    @property
    def iban_formate(self):
        from core.iban import formater_iban
        return formater_iban(self.numero_compte_bancaire) if self.numero_compte_bancaire else ""

    @property
    def iban_masque(self):
        """IBAN masqué : seuls les 4 derniers chiffres sont visibles (ex. « BE•• •••• •••• 7034 »)."""
        import re
        brut = re.sub(r"[^0-9A-Za-z]", "", self.numero_compte_bancaire or "").upper()
        if not brut:
            return ""
        if len(brut) <= 4:
            return brut
        masque = brut[:2] + "•" * (len(brut) - 6) + brut[-4:]
        return " ".join(masque[i:i + 4] for i in range(0, len(masque), 4))

    @property
    def iban_valide(self):
        from core.iban import erreur_iban
        return bool(self.numero_compte_bancaire) and erreur_iban(self.numero_compte_bancaire) is None

    def __str__(self):
        return f"{self.prenom} {self.nom}"






class Mecanicien(Utilisateur):
    class Meta:
        proxy = True  # Très important : pas de table supplémentaire, juste une vue "proxy"

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.get_role_display()}"





class UserLog(models.Model):
    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    action = models.CharField(max_length=255)

    date_action = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-date_action"]




class StatutTravailleur(models.TextChoices):
    EMPLOYE = "employe", _("Employé")
    OUVRIER = "ouvrier", _("Ouvrier")
    DIRIGEANT = "dirigeant", _("Dirigeant d'entreprise (administrateur / gérant)")


class Steuerklasse(models.IntegerChoices):
    I = 1, _("I – célibataire, divorcé(e)")
    II = 2, _("II – parent isolé (Entlastungsbetrag)")
    III = 3, _("III – marié(e), conjoint en classe V ou sans revenus")
    IV = 4, _("IV – marié(e), revenus comparables")
    V = 5, _("V – marié(e), conjoint en classe III")
    VI = 6, _("VI – deuxième emploi")


class Bundesland(models.TextChoices):
    BW = "BW", "Baden-Württemberg"
    BY = "BY", "Bayern"
    BE = "BE", "Berlin"
    BB = "BB", "Brandenburg"
    HB = "HB", "Bremen"
    HH = "HH", "Hamburg"
    HE = "HE", "Hessen"
    MV = "MV", "Mecklenburg-Vorpommern"
    NI = "NI", "Niedersachsen"
    NW = "NW", "Nordrhein-Westfalen"
    RP = "RP", "Rheinland-Pfalz"
    SL = "SL", "Saarland"
    SN = "SN", "Sachsen"
    ST = "ST", "Sachsen-Anhalt"
    SH = "SH", "Schleswig-Holstein"
    TH = "TH", "Thüringen"


class EffectifFrance(models.TextChoices):
    MOINS_11 = "moins_11", _("Moins de 11 salariés")
    DE_11_A_49 = "11_49", _("11 à 49 salariés")
    PLUS_50 = "50_et_plus", _("50 salariés et plus")


class CategorieNI(models.TextChoices):
    A = "A", _("A – standard")
    M = "M", _("M – moins de 21 ans (employeur 0 % jusqu'à l'UST)")
    H = "H", _("H – apprenti de moins de 25 ans (employeur 0 % jusqu'à l'UST)")
    C = "C", _("C – âge de la pension d'État atteint (pas de NI salarié)")
    X = "X", _("X – non soumis (moins de 16 ans)")


class PlanPretEtudiant(models.TextChoices):
    AUCUN = "", _("Aucun")
    PLAN_1 = "1", _("Plan 1")
    PLAN_2 = "2", _("Plan 2")
    PLAN_4 = "4", _("Plan 4 (Écosse)")
    PLAN_5 = "5", _("Plan 5")


class ModePension(models.TextChoices):
    NET_PAY = "net_pay", _("Net pay arrangement (déduite avant impôt)")
    RAS = "ras", _("Relief at source (déduite après impôt, 80 %)")


class StatutW4(models.TextChoices):
    SINGLE = "single", _("Single ou Married filing separately")
    MARRIED = "married", _("Married filing jointly")
    HEAD = "head", _("Head of household")


class CommissionParitaire(models.TextChoices):
    CP112 = "CP112", _("CP 112 – Entreprises de garage (ouvriers)")
    CP200 = "CP200", _("CP 200 – Employés (CPAE)")
    RMMMG = "RMMMG", _("Salaire minimum national (CP 100 / RMMMG)")
    AUTRE = "AUTRE", _("Autre (taux horaire manuel)")


class ClasseCP200(models.TextChoices):
    A = "A", _("Classe A – fonctions exécutives")
    B = "B", _("Classe B – fonctions de support")
    C = "C", _("Classe C – fonctions de gestion")
    D = "D", _("Classe D – fonctions consultatives")


class MajorationHeuresSup(models.IntegerChoices):
    VINGT = 20, _("20 %")
    CINQUANTE = 50, _("50 %")
    CENT = 100, _("100 % (dimanche / jour férié)")


class Carburant(models.TextChoices):
    ESSENCE = "essence", _("Essence")
    DIESEL = "diesel", _("Diesel")
    LPG = "lpg", _("LPG")
    CNG = "cng", _("CNG")
    ELECTRIQUE = "electrique", _("Électrique")


class CategorieCP112(models.TextChoices):
    A1 = "A1", _("A1 – 16,46 €/h")
    A2 = "A2", _("A1.1 / A2 – 17,20 €/h")
    A2_1 = "A2_1", _("A1.2 / A2.1 – 18,06 €/h")
    B1 = "B1", _("A2.2 / B1 – 18,92 €/h")
    B2 = "B2", _("B2 – 19,95 €/h")
    C1 = "C1", _("C1 – 20,98 €/h")
    C2 = "C2", _("C2 – 22,02 €/h")
    D1 = "D1", _("D1 – 23,05 €/h")
    D2 = "D2", _("D2 – 24,08 €/h")


class SituationFamiliale(models.TextChoices):
    ISOLE = "isole", _("Isolé")
    MARIE_DEUX_REVENUS = "marie_deux_revenus", _("Marié / cohabitant légal – conjoint avec revenus")
    MARIE_UN_REVENU = "marie_un_revenu", _("Marié / cohabitant légal – conjoint sans revenus")


class PorteJobPlus(models.TextChoices):
    QUATRE = "4", _("Inscrit au Forem depuis au moins 4 mois (< 25 ans ou 57 ans et +, max. CESS)")
    DOUZE = "12", _("Inscrit au Forem depuis au moins 12 mois")
    VINGT_QUATRE = "24", _("Inscrit au Forem depuis au moins 24 mois")
    APTITUDE = "aptitude", _("Aptitude réduite au travail")


class DiplomeTravailleur(models.TextChoices):
    AUCUN = "aucun", _("Sans diplôme / CEB")
    CESI = "cesi", _("Max. CESI (secondaire inférieur)")
    CESS = "cess", _("Max. CESS (secondaire supérieur)")
    SUPERIEUR = "superieur", _("Enseignement supérieur")


class AideTransitoire(models.TextChoices):
    IMPULSION_25 = "impulsion_25", _("Impulsion -25 ans")
    IMPULSION_12 = "impulsion_12", _("Impulsion 12 mois +")
    SESAM = "sesam", _("SESAM")
    TREMPLIN = "tremplin", _("Tremplin 24 mois +")
    APE = "ape", _("APE")
    AUTRE = "autre", _("Autre aide régionale")


class PaieUtilisateur(models.Model):
    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name="paies",
        verbose_name=_("Utilisateur")
    )

    mois = models.PositiveSmallIntegerField(
        verbose_name=_("Mois")
    )

    annee = models.PositiveIntegerField(
        verbose_name=_("Année")
    )

    salaire_brut_heure = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire brut / heure")
    )
    salaire_brut_mensuel = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire mensuel")
    )

    salaire_brut_mensuel_employeur = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire brut employeur")
    )

    nombre_jours_preste = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Nombre de jours prestés")
    )

    nombre_heures_preste = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0,
        verbose_name=_("Nombre d'heures prestées")
    )

    taux_charges_patronales = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Taux charges patronales")
    )

    taux_precompte_professionnel = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Taux précompte professionnel")
    )

    taux_onss = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Taux ONSS")
    )

    salaire_net_mois = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire net du mois")
    )

    conges_payes = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Congés payés")
    )

    salaire_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Salaire total")
    )


    # -------------------------
    # STATUT / COMMISSION PARITAIRE
    # -------------------------
    statut_travailleur = models.CharField(
        max_length=10,
        choices=StatutTravailleur.choices,
        default=StatutTravailleur.EMPLOYE,
        verbose_name=_("Statut"),
    )

    commission_paritaire = models.CharField(
        max_length=10,
        choices=CommissionParitaire.choices,
        default=CommissionParitaire.CP112,
        verbose_name=_("Commission paritaire"),
    )

    categorie_cp = models.CharField(
        max_length=10,
        choices=CategorieCP112.choices,
        blank=True,
        default="",
        verbose_name=_("Catégorie (CP 112)"),
        help_text=_("Si une catégorie est choisie, le taux horaire minimum de la CP est appliqué."),
    )

    # -------------------------
    # SITUATION FAMILIALE (précompte)
    # -------------------------
    situation_familiale = models.CharField(
        max_length=25,
        choices=SituationFamiliale.choices,
        default=SituationFamiliale.ISOLE,
        verbose_name=_("Situation familiale"),
    )

    parent_isole = models.BooleanField(
        default=False,
        verbose_name=_("Parent isolé avec enfant(s) à charge"),
    )

    nombre_enfants_charge = models.PositiveSmallIntegerField(
        default=0,
        verbose_name=_("Nombre d'enfants à charge"),
    )

    nombre_enfants_handicapes = models.PositiveSmallIntegerField(
        default=0,
        verbose_name=_("Dont enfants handicapés"),
        help_text=_("Un enfant handicapé compte pour deux."),
    )

    beneficiaire_handicape = models.BooleanField(
        default=False,
        verbose_name=_("Travailleur en situation de handicap"),
    )

    conjoint_handicape = models.BooleanField(
        default=False,
        verbose_name=_("Conjoint en situation de handicap"),
    )

    # -------------------------
    # CP 200 (employés)
    # -------------------------
    classe_cp200 = models.CharField(
        max_length=1, choices=ClasseCP200.choices, blank=True, default="",
        verbose_name=_("Classe de fonction (CP 200)"),
    )
    annees_experience = models.PositiveSmallIntegerField(
        default=0, verbose_name=_("Années d'expérience (CP 200)"),
    )
    anciennete_un_an = models.BooleanField(
        default=False,
        verbose_name=_("Au moins 1 an dans l'entreprise (barème II CP 200)"),
    )

    # -------------------------
    # RÉGIME DE TRAVAIL
    # -------------------------
    regime_travail = models.DecimalField(
        max_digits=5, decimal_places=2, default=100,
        verbose_name=_("Régime de travail (% d'un temps plein)"),
        help_text=_("100 = temps plein, 50 = mi-temps… Proratise le bonus à l'emploi et la réduction structurelle."),
    )

    # -------------------------
    # HEURES SUPPLÉMENTAIRES
    # -------------------------
    heures_supplementaires = models.DecimalField(
        max_digits=6, decimal_places=2, default=0,
        verbose_name=_("Heures supplémentaires"),
        help_text=_("Réduction de précompte limitée à 180 h par an."),
    )
    majoration_heures_sup = models.PositiveSmallIntegerField(
        choices=MajorationHeuresSup.choices, default=MajorationHeuresSup.CINQUANTE,
        verbose_name=_("Sursalaire des heures supplémentaires"),
    )

    # -------------------------
    # PÉCULE DE VACANCES / RÉDUCTIONS
    # -------------------------
    double_pecule_ce_mois = models.BooleanField(
        default=False,
        verbose_name=_("Payer le double pécule de vacances ce mois (employés)"),
    )
    # -------------------------
    # CONGÉS PAYÉS
    # -------------------------
    conges_jours_droit = models.DecimalField(
        max_digits=4, decimal_places=1, blank=True, null=True,
        verbose_name=_("Droit annuel aux vacances (jours)"),
        help_text=_("20 jours pour un temps plein (5 jours / semaine) ayant travaillé toute l'année précédente. "
                    "Vide : 20 jours × régime de travail."),
    )
    conges_jours_pris = models.DecimalField(
        max_digits=4, decimal_places=1, default=0,
        verbose_name=_("Jours de vacances pris ce mois"),
    )
    conges_jours_solde = models.DecimalField(
        max_digits=5, decimal_places=1, blank=True, null=True,
        verbose_name=_("Solde de jours de vacances (fin du mois)"),
    )
    conges_simple_pecule = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Simple pécule des jours pris (compris dans le salaire)"),
    )
    conges_pecule_ouvrier_annuel = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Pécule de vacances ouvrier estimé (annuel, caisse de vacances)"),
    )

    # -------------------------
    # PRIME DE FIN D'ANNÉE (13e MOIS)
    # -------------------------
    treizieme_mois_ce_mois = models.BooleanField(
        default=False,
        verbose_name=_("Payer la prime de fin d'année (13e mois) ce mois"),
        help_text=_("CP 200 : en décembre. CP 112 : au plus tard le 20 décembre (période du 1er décembre au 30 novembre)."),
    )
    treizieme_mois_mois_prestes = models.PositiveSmallIntegerField(
        default=12,
        validators=[MinValueValidator(0), MaxValueValidator(12)],
        verbose_name=_("Mois prestés ou assimilés (période de référence)"),
        help_text=_("12 = prime complète. Prorata pour une entrée ou une sortie en cours d'année."),
    )
    treizieme_mois_reference = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Montant de référence de la prime"),
        help_text=_("Vide : salaire mensuel brut (employé) ou taux horaire × 38 h × 52 / 12 × régime (ouvrier CP 112)."),
    )
    treizieme_mois_brut = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("13e mois brut"),
    )
    treizieme_mois_onss = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("13e mois – ONSS"),
    )
    treizieme_mois_precompte = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("13e mois – précompte"),
    )
    treizieme_mois_net = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("13e mois net"),
    )

    reduction_groupe_cible = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        verbose_name=_("Réduction groupe-cible – saisie manuelle (montant mensuel)"),
        help_text=_("Laisser à 0 pour le calcul automatique (premiers engagements, travailleurs âgés). "
                    "Un montant saisi remplace le calcul."),
    )

    # -------------------------
    # AIDES À L'EMPLOI (fédéral + Wallonie)
    # -------------------------
    date_entree_service = models.DateField(
        blank=True, null=True, verbose_name=_("Date d'entrée en service"),
        help_text=_("Début des aides à l'emploi (premiers engagements, Job Plus) si aucune autre date n'est saisie."),
    )
    premiers_engagements_rang = models.PositiveSmallIntegerField(
        default=0, validators=[MaxValueValidator(5)],
        verbose_name=_("Premiers engagements : rang du travailleur (1 à 5, 0 = non)"),
        help_text=_("Réduction ONSS fédérale : 1er travailleur 2.000 €/trimestre sans limite de durée ; "
                    "2e à 5e : 1.000 €/trimestre pendant 12 trimestres (depuis le 01/07/2026)."),
    )
    premiers_engagements_debut = models.DateField(
        blank=True, null=True, verbose_name=_("Premiers engagements : début du droit"),
    )
    aide_ages_active = models.BooleanField(
        default=False, verbose_name=_("Réduction travailleurs âgés (Impulsion 57+) activée avant le 01/07/2026"),
        help_text=_("Wallonie : 400 € (57 ans), 1.000 € (58–64 ans), 1.500 € (65 ans et +) par trimestre, "
                    "salaire trimestriel < 13.500 €, au plus tard jusqu'au 31/12/2029. Date de naissance requise."),
    )
    job_plus_porte = models.CharField(
        max_length=10, choices=PorteJobPlus.choices, blank=True, default="",
        verbose_name=_("Incitant Job Plus : porte d'entrée"),
        help_text=_("Wallonie, engagements depuis le 01/07/2026 : 1.000 €/mois temps plein (+ 200 € si moins de "
                    "20 ETP), 12 à 36 mois, minimum mi-temps. Travailleur domicilié en Wallonie."),
    )
    job_plus_diplome = models.CharField(
        max_length=10, choices=DiplomeTravailleur.choices, blank=True, default="",
        verbose_name=_("Diplôme du travailleur"),
    )
    job_plus_debut = models.DateField(
        blank=True, null=True, verbose_name=_("Incitant Job Plus : début de l'aide"),
    )
    entreprise_moins_20_etp = models.BooleanField(
        default=False, verbose_name=_("Entreprise de moins de 20 ETP (majoration Job Plus)"),
    )
    aide_transitoire_type = models.CharField(
        max_length=15, choices=AideTransitoire.choices, blank=True, default="",
        verbose_name=_("Ancienne aide wallonne en cours"),
        help_text=_("Aides activées avant le 01/07/2026 (Impulsion, SESAM, Tremplin, APE…) : "
                    "au plus tard jusqu'au 31/12/2029."),
    )
    aide_transitoire_montant = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Ancienne aide : montant mensuel"),
        help_text=_("Montant de la décision du Forem (allocation de travail ou subside)."),
    )
    aide_transitoire_fin = models.DateField(
        blank=True, null=True, verbose_name=_("Ancienne aide : date de fin"),
    )
    # Résultats
    reduction_groupe_cible_appliquee = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Réduction groupe-cible appliquée (mensuelle)"),
    )
    reduction_groupe_cible_source = models.CharField(max_length=20, blank=True, default="", editable=False)
    aide_job_plus = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Incitant Job Plus du mois (prime Forem)"),
    )
    aides_emploi_total = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Aides à recevoir (Job Plus + anciennes aides)"),
    )
    cout_net_apres_aides = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True,
        verbose_name=_("Coût employeur net après aides"),
    )

    # -------------------------
    # AVANTAGES EN NATURE
    # -------------------------
    atn_autres = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        verbose_name=_("Autres avantages en nature (montant mensuel)"),
        help_text=_("GSM, PC, internet, logement, chauffage…"),
    )
    voiture_societe = models.BooleanField(default=False, verbose_name=_("Voiture de société"))
    voiture_valeur_catalogue = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Valeur catalogue (TVAC, options comprises)"),
    )
    voiture_co2 = models.PositiveSmallIntegerField(
        blank=True, null=True, verbose_name=_("Émissions CO2 (g/km)"),
    )
    voiture_carburant = models.CharField(
        max_length=12, choices=Carburant.choices, default=Carburant.DIESEL,
        verbose_name=_("Carburant"),
    )
    voiture_date_immatriculation = models.DateField(
        blank=True, null=True, verbose_name=_("Date de 1re immatriculation"),
    )
    voiture_commandee_apres_07_2023 = models.BooleanField(
        default=False, verbose_name=_("Voiture thermique commandée après le 01/07/2023"),
    )
    voiture_contribution_personnelle = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        verbose_name=_("Contribution personnelle du travailleur (mensuelle)"),
    )

    # -------------------------
    # CALCUL INVERSÉ : à partir d'un coût employeur
    # -------------------------
    cout_employeur_cible = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True,
        validators=[MinValueValidator(0)],
        verbose_name=_("Coût employeur mensuel (calcul inversé)"),
        help_text=_("Budget mensuel total de l'employeur. Le salaire brut est alors calculé pour atteindre ce coût "
                    "(minimum de la commission paritaire respecté), puis l'ONSS, le précompte (selon la situation "
                    "familiale) et le net. Laisser vide pour un calcul à partir du salaire brut."),
    )

    # -------------------------
    # ALLEMAGNE (société établie en Allemagne : Lohnsteuer + Sozialversicherung)
    # -------------------------
    de_steuerklasse = models.PositiveSmallIntegerField(
        choices=Steuerklasse.choices, default=Steuerklasse.I, verbose_name=_("Classe d'impôt (Steuerklasse)"),
    )
    de_bundesland = models.CharField(
        max_length=2, choices=Bundesland.choices, blank=True, default="",
        verbose_name=_("Land (Bundesland)"),
        help_text=_("Taux de Kirchensteuer (8 % en Bavière et Bade-Wurtemberg, 9 % ailleurs) et assurance dépendance en Saxe."),
    )
    de_kirchensteuer = models.BooleanField(default=False, verbose_name=_("Soumis à la Kirchensteuer"))
    de_kinderfreibetraege = models.DecimalField(
        max_digits=4, decimal_places=1, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Kinderfreibeträge (nombre, ex. 0,5 / 1,0)"),
        help_text=_("Valeur figurant dans les ELStAM : réduit le Solidaritätszuschlag et la Kirchensteuer."),
    )
    de_kinderlos_zuschlag = models.BooleanField(
        default=True, verbose_name=_("Supplément dépendance sans enfant (23 ans et plus)"),
        help_text=_("+0,6 % à charge du salarié s'il n'a pas d'enfant. Le nombre d'enfants à charge (moins de 25 ans) "
                    "donne l'abattement à partir du 2e enfant."),
    )
    de_zusatzbeitrag_kv = models.DecimalField(
        max_digits=4, decimal_places=2, default=Decimal("2.90"), validators=[MinValueValidator(0)],
        verbose_name=_("Cotisation complémentaire de la caisse maladie (Zusatzbeitrag, %)"),
    )
    de_taux_umlagen = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("2.00"), validators=[MinValueValidator(0)],
        verbose_name=_("Umlagen U1 / U2 + Berufsgenossenschaft (%, employeur)"),
    )
    montant_soli = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True, verbose_name=_("Solidaritätszuschlag"),
    )
    montant_kirchensteuer = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True, verbose_name=_("Kirchensteuer"),
    )
    # Détail du calcul national (DE, FR, GB, US) : cotisations par branche, montants par organisme
    de_detail_cotisations = models.JSONField(blank=True, null=True, editable=False,
                                             verbose_name=_("Détail du calcul national"))

    # -------------------------
    # FRANCE (société établie en France : bulletin de paie, DSN, prélèvement à la source)
    # -------------------------
    fr_cadre = models.BooleanField(default=False, verbose_name=_("Cadre (AGIRC-ARRCO, APEC, prévoyance 1,50 %)"))
    fr_effectif = models.CharField(
        max_length=12, choices=EffectifFrance.choices, default=EffectifFrance.MOINS_11,
        verbose_name=_("Effectif de l'entreprise"),
        help_text=_("FNAL, formation professionnelle, versement mobilité et coefficient de la RGDU."),
    )
    fr_taux_at = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("2.00"), validators=[MinValueValidator(0)],
        verbose_name=_("Taux accidents du travail (AT/MP, %)"),
        help_text=_("Taux notifié par la CARSAT sur net-entreprises.fr."),
    )
    fr_taux_pas = models.DecimalField(
        max_digits=5, decimal_places=2, blank=True, null=True,
        validators=[MinValueValidator(0), MaxValueValidator(60)],
        verbose_name=_("Taux de prélèvement à la source (%)"),
        help_text=_("Taux personnalisé transmis par la DGFiP (retour DSN). Vide : grille du taux neutre."),
    )
    fr_taux_versement_mobilite = models.DecimalField(
        max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Versement mobilité (%, 11 salariés et plus)"),
    )
    fr_mutuelle_salarie = models.DecimalField(
        max_digits=8, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Complémentaire santé – part salariale (mensuelle)"),
    )
    fr_mutuelle_employeur = models.DecimalField(
        max_digits=8, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Complémentaire santé – part patronale (au moins 50 %)"),
    )
    fr_alsace_moselle = models.BooleanField(default=False, verbose_name=_("Établissement en Alsace-Moselle"))
    fr_rgdu = models.BooleanField(
        default=True, verbose_name=_("Appliquer la réduction générale (RGDU)"),
        help_text=_("Allègement des cotisations patronales jusqu'à 3 SMIC."),
    )

    # -------------------------
    # ROYAUME-UNI (PAYE / RTI)
    # -------------------------
    gb_tax_code = models.CharField(
        max_length=12, default="1257L", verbose_name=_("Tax code"),
        help_text=_("Code fourni par HMRC : 1257L, BR, D0, D1, NT, 0T, K…, préfixe S (Écosse) ou C (pays de Galles)."),
    )
    gb_categorie_ni = models.CharField(
        max_length=1, choices=CategorieNI.choices, default=CategorieNI.A,
        verbose_name=_("Catégorie National Insurance"),
    )
    gb_plan_pret = models.CharField(
        max_length=1, choices=PlanPretEtudiant.choices, blank=True, default="",
        verbose_name=_("Prêt étudiant (student loan)"),
    )
    gb_pret_postgrad = models.BooleanField(default=False, verbose_name=_("Prêt postgraduate (6 %)"))
    gb_pension_salarie = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("5.00"), validators=[MinValueValidator(0)],
        verbose_name=_("Pension – cotisation salarié (%)"),
    )
    gb_pension_employeur = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("3.00"), validators=[MinValueValidator(0)],
        verbose_name=_("Pension – cotisation employeur (%)"),
        help_text=_("Auto-enrolment : minimum 3 % employeur et 8 % au total sur les qualifying earnings."),
    )
    gb_pension_mode = models.CharField(
        max_length=8, choices=ModePension.choices, default=ModePension.NET_PAY,
        verbose_name=_("Mode de la pension"),
    )
    gb_pension_sur_total = models.BooleanField(
        default=False, verbose_name=_("Pension calculée sur tout le salaire"),
        help_text=_("Sinon : sur les qualifying earnings (de 6 240 à 50 270 £ par an)."),
    )
    gb_taux_bik_voiture = models.DecimalField(
        max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0)],
        verbose_name=_("Voiture : appropriate percentage (%)"),
        help_text=_("Pourcentage selon le CO2 (P11D). Vide : 4 % électrique, 37 % thermique."),
    )

    # -------------------------
    # ÉTATS-UNIS (Form W-4, FICA, FUTA / SUTA)
    # -------------------------
    us_statut_w4 = models.CharField(
        max_length=8, choices=StatutW4.choices, default=StatutW4.SINGLE,
        verbose_name=_("Statut fiscal (Form W-4, Step 1c)"),
    )
    us_w4_step2 = models.BooleanField(
        default=False, verbose_name=_("Form W-4 Step 2 coché (plusieurs emplois / conjoint actif)"),
    )
    us_w4_credits = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Step 3 : crédits pour personnes à charge (annuel)"),
    )
    us_w4_autres_revenus = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Step 4a : autres revenus (annuel)"),
    )
    us_w4_deductions = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Step 4b : déductions (annuel)"),
    )
    us_retenue_supplementaire = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        verbose_name=_("Step 4c : retenue supplémentaire (par paie)"),
    )
    us_taux_401k = models.DecimalField(
        max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name=_("401(k) – cotisation salarié (%, pré-impôt)"),
    )
    us_taux_abondement_401k = models.DecimalField(
        max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name=_("401(k) – abondement employeur (%)"),
    )
    us_taux_impot_etat = models.DecimalField(
        max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0)],
        verbose_name=_("Retenue d'impôt de l'État (%)"),
        help_text=_("Taux effectif de retenue de l'État. Vide : 0 % (ex. Texas, Floride, Nevada, Washington)."),
    )
    us_taux_suta = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("2.70"), validators=[MinValueValidator(0)],
        verbose_name=_("SUTA – taux de chômage de l'État (%)"),
    )
    us_plafond_suta = models.DecimalField(
        max_digits=10, decimal_places=2, default=Decimal("7000"), validators=[MinValueValidator(0)],
        verbose_name=_("SUTA – plafond annuel par salarié"),
    )

    # Retenues fiscales complémentaires : impôt de l'État (US), prêt étudiant (GB)
    # Autres pays européens (utilisateurs/paie_ue) : données propres au pays, {nom de l'option: valeur}
    parametres_pays = models.JSONField(blank=True, default=dict, verbose_name=_("Données de paie du pays"))

    montant_autres_impots = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Autres retenues fiscales (impôt d'État, prêt étudiant)"),
    )

    # -------------------------
    # DIRIGEANT D'ENTREPRISE (administrateur / gérant)
    # -------------------------
    dirigeant_remuneration_annuelle = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True,
        verbose_name=_("Rémunération brute annuelle du dirigeant"),
        help_text=_("Répartie en 12 mensualités. Pas d'ONSS salarié ni de cotisations patronales."),
    )
    dirigeant_bonus_taux_ca = models.DecimalField(
        max_digits=6, decimal_places=3, blank=True, null=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name=_("Bonus : pourcentage du chiffre d'affaires annuel"),
        help_text=_("Intéressement au chiffre d'affaires, imposable (précompte des allocations exceptionnelles)."),
    )
    dirigeant_chiffre_affaires = models.DecimalField(
        max_digits=14, decimal_places=2, blank=True, null=True,
        verbose_name=_("Chiffre d'affaires annuel HTVA (base du bonus)"),
        help_text=_("Vide : chiffre d'affaires de l'année repris de la comptabilité (comptes 70)."),
    )
    dirigeant_bonus_ce_mois = models.BooleanField(
        default=False, verbose_name=_("Payer le bonus sur le chiffre d'affaires ce mois"),
    )
    dirigeant_cotisations_prises_en_charge = models.BooleanField(
        default=False, verbose_name=_("Cotisations sociales d'indépendant payées par la société"),
        help_text=_("Sinon, le dirigeant les paie lui-même à sa caisse d'assurances sociales."),
    )
    dirigeant_cotisations_sociales = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Cotisations sociales d'indépendant (estimation mensuelle)"),
    )
    dirigeant_bonus_brut = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True, verbose_name=_("Bonus brut payé ce mois"),
    )
    dirigeant_bonus_precompte = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True, verbose_name=_("Bonus – précompte"),
    )
    dirigeant_bonus_net = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True, verbose_name=_("Bonus net"),
    )

    # -------------------------
    # RÉSULTATS DU CALCUL
    # -------------------------
    salaire_brut_majore = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Brut majoré (base ONSS)"),
    )

    montant_onss = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("ONSS travailleur"),
    )

    bonus_emploi = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Bonus à l'emploi"),
    )

    salaire_imposable = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Salaire imposable"),
    )

    montant_precompte = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Précompte professionnel"),
    )

    cotisations_patronales = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Cotisations patronales"),
    )
    montant_heures_sup = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Montant heures supplémentaires"),
    )
    atn_voiture = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("ATN voiture de société"),
    )
    atn_total = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Total avantages en nature"),
    )
    csss = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Cotisation spéciale de sécurité sociale"),
    )
    double_pecule_brut = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Double pécule brut"),
    )
    double_pecule_onss = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Double pécule – ONSS"),
    )
    double_pecule_precompte = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Double pécule – précompte"),
    )
    date_paiement = models.DateField(
        blank=True, null=True,
        verbose_name=_("Date de paiement du net"),
    )
    double_pecule_net = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Double pécule net"),
    )
    reduction_structurelle = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Réduction structurelle"),
    )
    cotisations_vacances = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Cotisations / provision vacances (employeur)"),
    )
    cotisation_co2 = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        verbose_name=_("Cotisation de solidarité CO2"),
    )

    # -------------------------
    # CALCUL
    # -------------------------
    @property
    def pays_paie(self):
        """Pays de la paie = pays (nationalité) de la société du travailleur : 'DE' → paie allemande, sinon belge."""
        from core.pays import pays_societe
        societe = getattr(self.utilisateur, "societe", None) if self.utilisateur_id else None
        return pays_societe(societe)

    @property
    def est_paie_allemande(self):
        return self.pays_paie == "DE"

    @property
    def moteur_paie(self):
        """Module de calcul du pays de la société (paie_allemagne, paie_france…) ou None (paie belge)."""
        from .paie_pays import moteur
        return moteur(self.pays_paie)

    @property
    def est_paie_nationale(self):
        """Paie calculée par un moteur national autre que belge (DE, FR, GB, US, pays de paie_ue)."""
        from .paie_pays import a_moteur_national
        return a_moteur_national(self.pays_paie)

    @property
    def regles_paie(self):
        """Libellés, organismes, échéances et devise de la paie du pays."""
        from .paie_pays import regles_paie
        return regles_paie(self.pays_paie)

    @property
    def devise(self):
        from .paie_pays import devise
        return devise(self.pays_paie)[1]

    def _voiture_dict(self):
        if not self.voiture_societe:
            return None
        return {
            "valeur_catalogue": self.voiture_valeur_catalogue,
            "co2": self.voiture_co2,
            "carburant": self.voiture_carburant,
            "date_immatriculation": self.voiture_date_immatriculation,
            "commandee_apres_07_2023": self.voiture_commandee_apres_07_2023,
            "contribution_personnelle": self.voiture_contribution_personnelle,
        }

    def _cumul_annee(self):
        """Salaires soumis des mois précédents de l'année (plafonds annuels américains)."""
        from decimal import Decimal
        z = Decimal("0")
        if not self.utilisateur_id or not self.annee or not self.mois:
            return {"brut": z}
        total = z
        for p in (PaieUtilisateur.objects.filter(utilisateur_id=self.utilisateur_id, annee=self.annee,
                                                 mois__lt=self.mois).exclude(pk=self.pk)):
            total += Decimal(p.salaire_brut_majore or p.salaire_brut_mensuel or 0)
        return {"brut": total}

    def _parametres_nationaux(self, pays):
        """Paramètres propres au pays, passés au moteur de calcul."""
        if pays == "FR":
            return {
                "cadre": self.fr_cadre, "effectif": self.fr_effectif, "taux_at": self.fr_taux_at,
                "taux_pas": self.fr_taux_pas, "taux_versement_mobilite": self.fr_taux_versement_mobilite,
                "mutuelle_salarie": self.fr_mutuelle_salarie, "mutuelle_employeur": self.fr_mutuelle_employeur,
                "alsace_moselle": self.fr_alsace_moselle, "rgdu": self.fr_rgdu,
            }
        if pays == "GB":
            return {
                "tax_code": self.gb_tax_code, "categorie_ni": self.gb_categorie_ni, "plan_pret": self.gb_plan_pret,
                "pret_postgrad": self.gb_pret_postgrad, "pension_salarie": self.gb_pension_salarie,
                "pension_employeur": self.gb_pension_employeur, "pension_mode": self.gb_pension_mode,
                "pension_sur_total": self.gb_pension_sur_total, "taux_bik_voiture": self.gb_taux_bik_voiture,
            }
        if pays == "US":
            return {
                "statut_w4": self.us_statut_w4, "step2": self.us_w4_step2, "credits_w4": self.us_w4_credits,
                "autres_revenus_w4": self.us_w4_autres_revenus, "deductions_w4": self.us_w4_deductions,
                "retenue_supplementaire": self.us_retenue_supplementaire, "taux_401k": self.us_taux_401k,
                "taux_abondement_401k": self.us_taux_abondement_401k, "taux_impot_etat": self.us_taux_impot_etat,
                "taux_suta": self.us_taux_suta, "plafond_suta": self.us_plafond_suta,
                "cumul_annee": self._cumul_annee(),
            }
        from .paie_pays import est_paie_ue
        if est_paie_ue(pays):
            return {
                "parametres": self.parametres_pays or {}, "enfants": self.nombre_enfants_charge,
                "cumul_annee": self._cumul_annee(),
            }
        return {}

    def _resultat_calcul_national(self, date_paie):
        """Appelle le moteur national (France, Royaume-Uni, États-Unis)."""
        pays = self.pays_paie
        return self.moteur_paie.calculer_paie(
            self.salaire_brut_mensuel,
            statut=self.statut_travailleur,
            regime_travail=self.regime_travail,
            taux_horaire=self.salaire_brut_heure,
            heures_sup=self.heures_supplementaires,
            majoration_heures_sup=self.majoration_heures_sup,
            atn_autres=self.atn_autres,
            voiture=self._voiture_dict(),
            date_paie=date_paie,
            conges_jours_pris=self.conges_jours_pris,
            conges_jours_droit=self.conges_jours_droit,
            **self._parametres_nationaux(pays),
        )

    def _resultat_calcul_allemagne(self, date_paie):
        from .paie_allemagne import calculer_paie as calculer_paie_de
        voiture = None
        if self.voiture_societe:
            voiture = {"valeur_catalogue": self.voiture_valeur_catalogue, "carburant": self.voiture_carburant,
                       "contribution_personnelle": self.voiture_contribution_personnelle}
        return calculer_paie_de(
            self.salaire_brut_mensuel,
            statut=self.statut_travailleur,
            steuerklasse=self.de_steuerklasse,
            kirchensteuer=self.de_kirchensteuer,
            bundesland=self.de_bundesland,
            kinderfreibetraege=self.de_kinderfreibetraege,
            nombre_enfants=self.nombre_enfants_charge,
            kinderlos_zuschlag=self.de_kinderlos_zuschlag,
            zusatzbeitrag=self.de_zusatzbeitrag_kv,
            taux_umlagen=self.de_taux_umlagen,
            regime_travail=self.regime_travail,
            taux_horaire=self.salaire_brut_heure,
            heures_sup=self.heures_supplementaires,
            majoration_heures_sup=self.majoration_heures_sup,
            atn_autres=self.atn_autres,
            voiture=voiture,
            date_paie=date_paie,
            conges_jours_pris=self.conges_jours_pris,
            conges_jours_droit=self.conges_jours_droit,
        )

    def _resultat_calcul(self):
        """Appelle le moteur de calcul du pays de la société (Allemagne ou Belgique)."""
        from datetime import date
        from .paie_belgique import calculer_paie

        if self.est_paie_nationale:
            try:
                date_paie = date(int(self.annee), int(self.mois), 1)
            except (TypeError, ValueError):
                date_paie = date.today()
            if self.est_paie_allemande:
                return self._resultat_calcul_allemagne(date_paie)
            return self._resultat_calcul_national(date_paie)

        voiture = None
        if self.voiture_societe:
            voiture = {
                "valeur_catalogue": self.voiture_valeur_catalogue,
                "co2": self.voiture_co2,
                "carburant": self.voiture_carburant,
                "date_immatriculation": self.voiture_date_immatriculation,
                "commandee_apres_07_2023": self.voiture_commandee_apres_07_2023,
                "contribution_personnelle": self.voiture_contribution_personnelle,
            }

        try:
            date_paie = date(int(self.annee), int(self.mois), 1)
        except (TypeError, ValueError):
            date_paie = date.today()

        if self.statut_travailleur == "dirigeant":
            from .paie_belgique import calculer_paie_dirigeant
            return calculer_paie_dirigeant(
                self.dirigeant_remuneration_annuelle,
                brut_mensuel=self.salaire_brut_mensuel,
                situation_familiale=self.situation_familiale,
                nombre_enfants=self.nombre_enfants_charge,
                nombre_enfants_handicapes=self.nombre_enfants_handicapes,
                parent_isole=self.parent_isole,
                beneficiaire_handicape=self.beneficiaire_handicape,
                conjoint_handicape=self.conjoint_handicape,
                atn_autres=self.atn_autres,
                voiture=voiture,
                date_paie=date_paie,
                bonus={"chiffre_affaires": self.dirigeant_chiffre_affaires, "taux": self.dirigeant_bonus_taux_ca,
                       "payer": self.dirigeant_bonus_ce_mois} if self.dirigeant_bonus_taux_ca else None,
                cotisations_prises_en_charge=self.dirigeant_cotisations_prises_en_charge,
            )

        aides = self._aides_emploi(date_paie)
        r = calculer_paie(
            self.salaire_brut_mensuel,
            statut=self.statut_travailleur,
            taux_patronal=self.taux_charges_patronales,
            situation_familiale=self.situation_familiale,
            nombre_enfants=self.nombre_enfants_charge,
            nombre_enfants_handicapes=self.nombre_enfants_handicapes,
            parent_isole=self.parent_isole,
            beneficiaire_handicape=self.beneficiaire_handicape,
            conjoint_handicape=self.conjoint_handicape,
            regime_travail=self.regime_travail,
            taux_horaire=self.salaire_brut_heure,
            heures_sup=self.heures_supplementaires,
            majoration_heures_sup=self.majoration_heures_sup,
            atn_autres=self.atn_autres,
            voiture=voiture,
            date_paie=date_paie,
            double_pecule=self.double_pecule_ce_mois,
            reduction_groupe_cible=aides["reduction_groupe_cible"],
            treizieme_mois=self.parametres_treizieme_mois(),
            conges_jours_pris=self.conges_jours_pris,
            conges_jours_droit=self.conges_jours_droit,
        )
        r["aides"] = aides
        return r

    def _aides_emploi(self, date_paie):
        """Aides à l'emploi du mois (premiers engagements, travailleurs âgés, Job Plus, anciennes aides wallonnes)."""
        from decimal import Decimal
        from .aides_emploi_belgique import calculer_aides
        z = Decimal("0")
        fraction = (Decimal(self.regime_travail or 100) / 100) or Decimal("1")
        brut = Decimal(self.salaire_brut_mensuel or 0)
        if self.heures_supplementaires and self.salaire_brut_heure:
            brut += (Decimal(self.heures_supplementaires) * Decimal(self.salaire_brut_heure)
                     * (1 + Decimal(self.majoration_heures_sup or 50) / 100))
        if self.statut_travailleur == "ouvrier":
            brut *= Decimal("1.08")
        naissance = getattr(self.utilisateur, "date_naissance", None) if self.utilisateur_id else None
        entree = self.date_entree_service
        return calculer_aides(
            date_paie, fraction=fraction, brut_mensuel_onss=brut, naissance=naissance,
            pe_rang=self.premiers_engagements_rang, pe_debut=self.premiers_engagements_debut or entree,
            ages_active=self.aide_ages_active,
            job_plus_porte=self.job_plus_porte, job_plus_debut=self.job_plus_debut or entree,
            diplome=self.job_plus_diplome, moins_20_etp=self.entreprise_moins_20_etp,
            transitoire_montant=self.aide_transitoire_montant if self.aide_transitoire_type else z,
            transitoire_fin=self.aide_transitoire_fin,
            reduction_manuelle=self.reduction_groupe_cible,
        )

    def _enregistrer_aides(self, r):
        """Résultats des aides à l'emploi (Belgique, travailleur salarié)."""
        from decimal import Decimal
        aides = (r or {}).get("aides")
        if not aides:
            self.reduction_groupe_cible_appliquee = self.aide_job_plus = self.aides_emploi_total = None
            self.reduction_groupe_cible_source = ""
            self.cout_net_apres_aides = self.salaire_total
            return
        self.reduction_groupe_cible_appliquee = r.get("reduction_groupe_cible") or Decimal("0")
        self.reduction_groupe_cible_source = aides["source_rgc"] if self.reduction_groupe_cible_appliquee else ""
        self.aide_job_plus = aides["job_plus"] or None
        self.aides_emploi_total = aides["total_aides"] or None
        self.cout_net_apres_aides = ((self.salaire_total or Decimal("0")) - aides["total_aides"]).quantize(Decimal("0.01"))

    @property
    def aides_emploi_alertes(self):
        """Messages sur les aides à l'emploi (conditions non remplies, fin proche…)."""
        from datetime import date
        from .aides_emploi_belgique import FIN_TRANSITOIRE, job_plus
        alertes = []
        if self.pays_paie != "BE" or self.statut_travailleur == "dirigeant":
            return alertes
        try:
            date_paie = date(int(self.annee), int(self.mois), 1)
        except (TypeError, ValueError):
            return alertes
        naissance = getattr(self.utilisateur, "date_naissance", None) if self.utilisateur_id else None
        if self.job_plus_porte:
            debut = self.job_plus_debut or self.date_entree_service
            if not debut:
                alertes.append(_("Job Plus : indiquez la date d'entrée en service ou le début de l'aide."))
            else:
                fraction = (Decimal(self.regime_travail or 100) / 100) or Decimal("1")
                info = job_plus(self.job_plus_porte, debut, date_paie, naissance, self.job_plus_diplome,
                                self.entreprise_moins_20_etp, fraction)
                if info:
                    alertes += {
                        "avant_reforme": [_("Job Plus : seuls les engagements à partir du 01/07/2026 y donnent droit.")],
                        "conditions": [_("Job Plus : conditions d'âge ou de diplôme non remplies pour cette porte d'entrée "
                                         "(date de naissance et diplôme requis).")],
                        "mi_temps": [_("Job Plus : le travailleur doit être occupé au moins à mi-temps.")],
                        "hors_periode": [_("Job Plus : ce mois est en dehors de la période de l'aide (%(d)s mois).")
                                         % {"d": info["duree"]}],
                    }.get(info["alerte"], [])
                    if info["mensuel"] and info["mois_restants"] <= 2:
                        alertes.append(_("Job Plus : fin de l'aide le %(fin)s.") % {"fin": info["fin"].strftime("%d/%m/%Y")})
        if self.aide_ages_active and not naissance:
            alertes.append(_("Travailleurs âgés : la date de naissance du travailleur est requise."))
        if (self.premiers_engagements_rang and not (self.premiers_engagements_debut or self.date_entree_service)):
            alertes.append(_("Premiers engagements : indiquez la date d'entrée en service ou le début du droit."))
        if self.aide_transitoire_type and date_paie > FIN_TRANSITOIRE:
            alertes.append(_("Les anciennes aides wallonnes ont pris fin le 31/12/2029."))
        return alertes

    @property
    def reduction_groupe_cible_libelle(self):
        src = self.reduction_groupe_cible_source or ""
        if src == "manuelle":
            return _("saisie manuelle")
        if src.startswith("pe"):
            return _("Premiers engagements – travailleur n° %(n)s") % {"n": src[2:]}
        if src.startswith("ages"):
            return _("Travailleurs âgés (Wallonie) – %(age)s ans") % {"age": src[4:]}
        return ""

    def parametres_treizieme_mois(self):
        """{"reference", "mois"} si la prime de fin d'année est payée ce mois, sinon None."""
        from decimal import Decimal
        from .paie_belgique import HEURES_MOIS_TEMPS_PLEIN
        if not self.treizieme_mois_ce_mois:
            return None
        reference = self.treizieme_mois_reference
        if not reference:
            fraction = Decimal(self.regime_travail or 100) / 100
            if self.statut_travailleur == "ouvrier" and self.salaire_brut_heure:
                # CP 112 : taux horaire × horaire hebdomadaire (38 h × régime) × 52 / 12
                reference = (Decimal(self.salaire_brut_heure) * HEURES_MOIS_TEMPS_PLEIN * fraction).quantize(Decimal("0.01"))
            else:
                reference = self.salaire_brut_mensuel or Decimal("0")
        return {"reference": reference, "mois": self.treizieme_mois_mois_prestes}

    def jours_conges_pris_annee(self):
        """Jours de vacances pris dans l'année jusqu'à ce mois inclus (toutes les paies du travailleur)."""
        from decimal import Decimal
        from django.db.models import Sum
        if not self.utilisateur_id or not self.annee or not self.mois:
            return Decimal(self.conges_jours_pris or 0)
        autres = (
            PaieUtilisateur.objects.filter(utilisateur_id=self.utilisateur_id, annee=self.annee, mois__lt=self.mois)
            .exclude(pk=self.pk)
            .aggregate(t=Sum("conges_jours_pris"))["t"] or Decimal("0")
        )
        return autres + Decimal(self.conges_jours_pris or 0)

    def _date_bareme(self):
        """Premier jour du mois de la paie (les barèmes belges changent en cours d'année)."""
        from datetime import date
        try:
            return date(int(self.annee), int(self.mois), 1)
        except (TypeError, ValueError):
            return date.today()

    def calculer(self):
        """Calcule la paie complète (brut → net, coût employeur)."""
        from datetime import date
        from decimal import Decimal
        from .paie_belgique import calculer_paie, minimum_cp, TAUX_ONSS_TRAVAILLEUR

        fraction = (Decimal(self.regime_travail or 100) / 100) or Decimal("1")

        if self.cout_employeur_cible and not getattr(self, "_resolution_en_cours", False):
            return self._calculer_depuis_cout()

        if self.est_paie_nationale:
            return self._calculer_national()

        if self.statut_travailleur == "dirigeant":
            return self._calculer_dirigeant()

        taux_cp, mensuel_cp = minimum_cp(
            self.commission_paritaire,
            categorie=self.categorie_cp,
            classe=self.classe_cp200,
            experience=self.annees_experience,
            bareme_ii=self.anciennete_un_an,
            annee=self._date_bareme(),
        )

        # Le taux horaire ne peut pas être inférieur au minimum de la CP
        if taux_cp and (not self.salaire_brut_heure or self.salaire_brut_heure < taux_cp):
            self.salaire_brut_heure = taux_cp

        heures = self.nombre_heures_preste or Decimal("0")
        if heures > 0 and self.salaire_brut_heure:
            self.salaire_brut_mensuel = (heures * self.salaire_brut_heure).quantize(Decimal("0.01"))
        elif mensuel_cp:
            minimum = (mensuel_cp * fraction).quantize(Decimal("0.01"))
            if not self.salaire_brut_mensuel or self.salaire_brut_mensuel < minimum:
                self.salaire_brut_mensuel = minimum

        if not self.salaire_brut_mensuel:
            return None

        if not self.salaire_brut_heure and fraction:
            self.salaire_brut_heure = (
                self.salaire_brut_mensuel / (Decimal("164.67") * fraction)
            ).quantize(Decimal("0.01"))

        r = self._resultat_calcul()

        self.montant_heures_sup = r["montant_heures_sup"]
        self.salaire_brut_majore = r["brut_majore"]
        self.taux_onss = TAUX_ONSS_TRAVAILLEUR
        self.montant_onss = r["onss"]
        self.bonus_emploi = r["bonus_emploi"]
        self.atn_voiture = r["atn_voiture"]
        self.atn_total = r["atn_total"]
        self.salaire_imposable = r["imposable"]
        self.montant_precompte = r["precompte"]
        self.taux_precompte_professionnel = r["taux_precompte"]
        self.csss = r["csss"]
        pecule = r["double_pecule"] or {}
        self.double_pecule_brut = pecule.get("brut")
        self.double_pecule_net = pecule.get("net")
        self.double_pecule_onss = pecule.get("onss")
        self.double_pecule_precompte = pecule.get("precompte")
        prime = r["treizieme_mois"] or {}
        self.treizieme_mois_brut = prime.get("brut")
        self.treizieme_mois_onss = prime.get("onss")
        self.treizieme_mois_precompte = prime.get("precompte")
        self.treizieme_mois_net = prime.get("net")
        conges = r["conges"]
        self.conges_simple_pecule = conges["simple_pecule"] or None
        self.conges_pecule_ouvrier_annuel = conges["pecule_ouvrier_annuel"] or None
        self.conges_jours_solde = (conges["droit"] - self.jours_conges_pris_annee()).quantize(Decimal("0.1"))
        self.salaire_net_mois = r["net"]
        self.taux_charges_patronales = r["taux_patronal"]
        self.cotisations_patronales = r["cotisations_patronales_nettes"]
        self.reduction_structurelle = r["reduction_structurelle"]
        self.cotisations_vacances = r["vacances_employeur"]
        self.cotisation_co2 = r["cotisation_co2"]
        self.salaire_brut_mensuel_employeur = r["brut_employeur"]
        self.salaire_total = (
            r["brut_employeur"] + (self.conges_payes or Decimal("0"))
        ).quantize(Decimal("0.01"))
        self._enregistrer_aides(r)
        return r

    # Salaire horaire minimum légal par pays (le taux horaire saisi ne peut pas être inférieur)
    @staticmethod
    def _minimum_horaire(pays):
        from decimal import Decimal
        if pays == "DE":
            from .paie_allemagne import MINDESTLOHN
            return MINDESTLOHN
        if pays == "FR":
            from .paie_france import SMIC_HORAIRE
            return SMIC_HORAIRE
        if pays == "GB":
            from .paie_royaume_uni import NATIONAL_LIVING_WAGE
            return NATIONAL_LIVING_WAGE
        if pays == "US":
            from .paie_etats_unis import SALAIRE_MINIMUM_FEDERAL
            return SALAIRE_MINIMUM_FEDERAL
        from .paie_pays import est_paie_ue, moteur
        if est_paie_ue(pays):
            return moteur(pays).MINIMUM_HORAIRE
        return Decimal("0")

    @staticmethod
    def _json(valeur):
        """Decimal → str (récursif) pour le stockage JSON du détail."""
        from decimal import Decimal
        if isinstance(valeur, Decimal):
            return str(valeur)
        if isinstance(valeur, dict):
            return {k: PaieUtilisateur._json(v) for k, v in valeur.items()}
        if isinstance(valeur, (list, tuple)):
            return [PaieUtilisateur._json(v) for v in valeur]
        return valeur

    def _calculer_national(self):
        """
        Paie nationale (Allemagne, France, Royaume-Uni, États-Unis) : salaire minimum légal du pays,
        impôt retenu à la source, cotisations sociales salarié et employeur selon le moteur du pays.
        """
        from decimal import Decimal
        z = Decimal("0")
        pays = self.pays_paie
        module = self.moteur_paie
        heures_temps_plein = getattr(module, "HEURES_MOIS_TEMPS_PLEIN", Decimal("173.33"))
        fraction = (Decimal(self.regime_travail or 100) / 100) or Decimal("1")
        dirigeant = self.statut_travailleur == "dirigeant"

        if dirigeant and self.dirigeant_remuneration_annuelle:
            self.salaire_brut_mensuel = (Decimal(self.dirigeant_remuneration_annuelle) / 12).quantize(Decimal("0.01"))
        minimum = self._minimum_horaire(pays)
        if not dirigeant and self.salaire_brut_heure and self.salaire_brut_heure < minimum:
            self.salaire_brut_heure = minimum      # le taux horaire ne peut pas être inférieur au minimum légal
        heures = self.nombre_heures_preste or z
        if heures > 0 and self.salaire_brut_heure:
            self.salaire_brut_mensuel = (heures * self.salaire_brut_heure).quantize(Decimal("0.01"))
        if not self.salaire_brut_mensuel:
            return None
        if not self.salaire_brut_heure and fraction:
            self.salaire_brut_heure = (self.salaire_brut_mensuel / (heures_temps_plein * fraction)).quantize(Decimal("0.01"))

        # champs propres à la Belgique : sans objet
        self.commission_paritaire = self.commission_paritaire or "AUTRE"
        self.double_pecule_ce_mois = False
        self.treizieme_mois_ce_mois = False

        r = self._resultat_calcul()
        self.montant_heures_sup = r["montant_heures_sup"]
        self.salaire_brut_majore = r["brut_majore"]
        self.taux_onss = (r["sv_an"] / r["brut_majore"] * 100).quantize(Decimal("0.01")) if r["brut_majore"] else z
        self.montant_onss = r["sv_an"]
        self.bonus_emploi = z
        self.atn_voiture = r["atn_voiture"]
        self.atn_total = r["atn_total"]
        self.salaire_imposable = r["imposable"]
        self.montant_precompte = r["precompte"]
        self.taux_precompte_professionnel = r["taux_precompte"]
        self.montant_soli = r.get("soli") or (z if pays == "DE" else None)
        self.montant_kirchensteuer = r.get("kirchensteuer") or (z if pays == "DE" else None)
        self.montant_autres_impots = (r.get("impot_etat") or r.get("pret_etudiant") or z) if pays in ("GB", "US") else None
        self.csss = z
        if pays == "DE":
            self.de_detail_cotisations = self._json({
                "pays": "DE", "sv": r["sv"], "autres": r["autres_patronales"],
                "minijob": r["minijob"], "midijob": r["midijob"], "pauschsteuer": r["pauschsteuer"],
            })
        else:
            self.de_detail_cotisations = self._json({
                "pays": pays,
                "par_organisme": r.get("par_organisme") or {},
                "lignes": r.get("lignes_cotisations") or [],
                "reduction_generale": r.get("reduction_generale"),
                "coefficient_rgdu": r.get("coefficient_rgdu"),
                "impots_total": r.get("impots_total"),
                "brut": r.get("brut") if r.get("moteur_ue") else None,     # prime du mois comprise
            })
        self.double_pecule_brut = self.double_pecule_net = None
        self.double_pecule_onss = self.double_pecule_precompte = None
        self.treizieme_mois_brut = self.treizieme_mois_net = None
        self.treizieme_mois_onss = self.treizieme_mois_precompte = None
        self.dirigeant_cotisations_sociales = None
        self.dirigeant_bonus_brut = self.dirigeant_bonus_precompte = self.dirigeant_bonus_net = None
        conges = r["conges"]
        self.conges_simple_pecule = None
        self.conges_pecule_ouvrier_annuel = None
        self.conges_jours_solde = (conges["droit"] - self.jours_conges_pris_annee()).quantize(Decimal("0.1"))
        self.salaire_net_mois = r["net"]
        self.taux_charges_patronales = r["taux_patronal"]
        self.cotisations_patronales = r["cotisations_patronales_nettes"]
        self.reduction_structurelle = r.get("reduction_generale") or z     # France : RGDU
        self.cotisations_vacances = z
        self.cotisation_co2 = z
        self.salaire_brut_mensuel_employeur = r["brut_employeur"]
        self.salaire_total = (r["brut_employeur"] + (self.conges_payes or z)).quantize(Decimal("0.01"))
        return r

    # nom historique (Allemagne, premier pays ajouté)
    _calculer_allemagne = _calculer_national

    @staticmethod
    def _cout_mensuel(r):
        """Coût employeur du mois hors primes ponctuelles (13e mois, bonus du dirigeant)."""
        from decimal import Decimal
        z = Decimal("0")
        cout = r["brut_employeur"]
        prime = r.get("treizieme_mois") or {}
        if prime:
            cout -= (prime.get("brut") or z) + (prime.get("cotisations_patronales") or z) + (prime.get("cotisations_vacances") or z)
        bonus = r.get("bonus") or {}
        cout -= bonus.get("brut") or z
        return cout

    def _calculer_depuis_cout(self):
        """
        Calcul inversé : cherche le salaire brut mensuel dont le coût employeur (brut + cotisations patronales
        nettes + provision / cotisation vacances + CO2) égale le budget, puis calcule la paie complète.
        Le minimum de la commission paritaire reste appliqué (alerte_cout_cible si le budget est trop bas).
        """
        from decimal import Decimal, ROUND_DOWN
        cible = Decimal(self.cout_employeur_cible)
        dirigeant = self.statut_travailleur == "dirigeant"
        self.alerte_cout_cible = None
        taux_saisi = self.salaire_brut_heure     # taux horaire encodé (sinon : minimum de la CP / taux effectif)
        self._resolution_en_cours = True
        try:
            self.nombre_heures_preste = Decimal("0")   # le brut découle du coût, pas des heures

            def essai(brut):
                self.salaire_brut_mensuel = brut
                if dirigeant:
                    self.dirigeant_remuneration_annuelle = brut * 12
                r = self.calculer()
                return self._cout_mensuel(r) if r else Decimal("0")

            bas, haut = Decimal("0"), cible
            for _i in range(45):
                milieu = ((bas + haut) / 2).quantize(Decimal("0.0001"))
                if essai(milieu) <= cible:
                    bas = milieu
                else:
                    haut = milieu
            brut = bas.quantize(Decimal("0.01"), rounding=ROUND_DOWN)
            r = None
            if brut > 0:
                self.salaire_brut_mensuel = brut
                if dirigeant:
                    self.dirigeant_remuneration_annuelle = brut * 12
                r = self.calculer()
            if r is None or self._cout_mensuel(r) > cible + Decimal("0.05"):
                # Budget sous le minimum de la CP : salaire minimum appliqué
                self.salaire_brut_mensuel = None
                r = self.calculer()
                if r:
                    self.alerte_cout_cible = self._cout_mensuel(r)
            if r and not dirigeant and self.salaire_brut_mensuel:
                if taux_saisi and self.salaire_brut_heure == taux_saisi:
                    # Taux horaire imposé : nombre d'heures que le budget permet
                    self.nombre_heures_preste = (self.salaire_brut_mensuel / taux_saisi).quantize(Decimal("0.01"))
                else:
                    # Commission paritaire : taux horaire effectif sur un horaire de 38 h / semaine × régime
                    fraction = (Decimal(self.regime_travail or 100) / 100) or Decimal("1")
                    heures_ref = (getattr(self.moteur_paie, "HEURES_MOIS_TEMPS_PLEIN", Decimal("164.67"))
                                  if self.est_paie_nationale else Decimal("164.67"))
                    self.salaire_brut_heure = (self.salaire_brut_mensuel / (heures_ref * fraction)).quantize(Decimal("0.01"))
            return r
        finally:
            self._resolution_en_cours = False

    def _calculer_dirigeant(self):
        """Dirigeant : rémunération annuelle / 12, bonus sur CA, pas d'ONSS ni de congés payés salarié."""
        from decimal import Decimal
        z = Decimal("0")
        if self.dirigeant_remuneration_annuelle:
            self.salaire_brut_mensuel = (Decimal(self.dirigeant_remuneration_annuelle) / 12).quantize(Decimal("0.01"))
        if not self.salaire_brut_mensuel:
            return None
        self.commission_paritaire = "AUTRE"
        self.categorie_cp = ""
        self.heures_supplementaires = z
        self.double_pecule_ce_mois = False
        self.treizieme_mois_ce_mois = False
        r = self._resultat_calcul()
        bonus = r.get("bonus") or {}
        self.montant_heures_sup = z
        self.salaire_brut_majore = r["brut"]
        self.taux_onss = z
        self.montant_onss = z
        self.bonus_emploi = z
        self.atn_voiture = r["atn_voiture"]
        self.atn_total = r["atn_total"]
        self.salaire_imposable = r["imposable"]
        self.montant_precompte = r["precompte"]
        self.taux_precompte_professionnel = r["taux_precompte"]
        self.csss = z
        self.double_pecule_brut = self.double_pecule_net = None
        self.double_pecule_onss = self.double_pecule_precompte = None
        self.treizieme_mois_brut = self.treizieme_mois_net = None
        self.treizieme_mois_onss = self.treizieme_mois_precompte = None
        self.conges_simple_pecule = None
        self.conges_pecule_ouvrier_annuel = None
        self.conges_jours_solde = None
        self.dirigeant_cotisations_sociales = r["cotisations_sociales"]
        self.dirigeant_bonus_brut = bonus.get("brut") or None
        self.dirigeant_bonus_precompte = bonus.get("precompte") or None
        self.dirigeant_bonus_net = bonus.get("net") or None
        self.salaire_net_mois = r["net"]
        self.taux_charges_patronales = z
        self.cotisations_patronales = z
        self.reduction_structurelle = z
        self.cotisations_vacances = z
        self.cotisation_co2 = r["cotisation_co2"]
        self.salaire_brut_mensuel_employeur = r["brut_employeur"]
        self.salaire_total = (r["brut_employeur"] + (self.conges_payes or z)).quantize(Decimal("0.01"))
        return r

    # -------------------------
    # FICHE DE PAIE (PDF travailleur – sans coût employeur)
    # -------------------------
    def fiche_paie(self):
        """Lignes détaillées de la fiche de paie (base, taux, montant), sans les charges patronales."""
        from decimal import Decimal
        from .paie_belgique import (TAUX_ONSS_TRAVAILLEUR, COEF_BRUT_MAJORE_OUVRIER,
                                    REDUCTION_PP_HEURES_SUP, DOUBLE_PECULE_TAUX, DOUBLE_PECULE_PART_ONSS,
                                    PECULE_OUVRIER_TAUX)
        z = Decimal("0")
        r = self._resultat_calcul() if self.salaire_brut_mensuel else None
        if not r:
            return None

        devise = self.devise

        def ligne(libelle, base=None, taux=None, montant=None, signe="", style="", unite_taux="%", unite=None):
            return {"libelle": libelle, "base": base, "taux": taux, "unite_taux": unite_taux,
                    "montant": montant, "signe": signe, "style": style, "unite": unite or devise}

        if r.get("moteur_ue") or r.get("pays") in ("DE", "FR", "GB", "US"):
            return {"lignes": self.moteur_paie.lignes_fiche(
                        r, ligne, self.salaire_brut_heure, self.nombre_heures_preste or None,
                        self.heures_supplementaires, int(self.majoration_heures_sup or 0), devise=devise),
                    "net": r["net"], "resultat": r}

        if self.statut_travailleur == "dirigeant":
            return self._fiche_dirigeant(r, ligne)

        maj = int(self.majoration_heures_sup or 50)
        heures = self.nombre_heures_preste or z
        lignes = []

        # ---- Rémunération brute
        lignes.append(ligne(_("Salaire de base"),
                            base=heures if heures else None,
                            taux=self.salaire_brut_heure, unite_taux="€/h",
                            montant=r["brut_base"], signe="+"))
        if r["montant_heures_sup"]:
            lignes.append(ligne(_("Heures supplémentaires (majoration %(m)s %%)") % {"m": maj},
                                base=self.heures_supplementaires,
                                taux=((self.salaire_brut_heure or z) * (1 + Decimal(maj) / 100)).quantize(Decimal("0.01")),
                                unite_taux="€/h", montant=r["montant_heures_sup"], signe="+"))
        lignes.append(ligne(_("Rémunération brute"), montant=r["brut"], style="total"))

        # ---- ONSS
        if self.statut_travailleur == "ouvrier":
            lignes.append(ligne(_("Brut soumis à l'ONSS (ouvrier : 108 %)"), base=r["brut"],
                                taux=(COEF_BRUT_MAJORE_OUVRIER * 100).quantize(Decimal("0.01")),
                                montant=r["brut_majore"], style="info"))
        lignes.append(ligne(_("Cotisation ONSS personnelle"), base=r["brut_majore"],
                            taux=TAUX_ONSS_TRAVAILLEUR, montant=r["onss_brut"], signe="-"))
        if r["bonus_emploi"]:
            lignes.append(ligne(_("Bonus à l'emploi (réduction ONSS)"), montant=r["bonus_emploi"], signe="+"))
        lignes.append(ligne(_("Retenue ONSS nette"), montant=r["onss"], signe="-", style="sous-total"))

        # ---- Avantages de toute nature
        atn_autres = (r["atn_total"] - r["atn_voiture"])
        if r["atn_voiture"]:
            lignes.append(ligne(_("Avantage de toute nature – voiture de société"), montant=r["atn_voiture"], signe="+"))
        if atn_autres:
            lignes.append(ligne(_("Autres avantages de toute nature"), montant=atn_autres, signe="+"))

        lignes.append(ligne(_("Rémunération imposable"), montant=r["imposable"], style="total"))

        # ---- Précompte professionnel
        if r["reduction_heures_sup"]:
            lignes.append(ligne(_("Réduction de précompte – heures supplémentaires"),
                                base=(self.heures_supplementaires or z) * (self.salaire_brut_heure or z),
                                taux=(REDUCTION_PP_HEURES_SUP.get(maj, Decimal("0.5775")) * 100).quantize(Decimal("0.01")),
                                montant=r["reduction_heures_sup"], style="info"))
        lignes.append(ligne(_("Précompte professionnel"), base=r["imposable"],
                            taux=r["taux_precompte"], montant=r["precompte"], signe="-"))

        # ---- Cotisation spéciale de sécurité sociale
        lignes.append(ligne(_("Cotisation spéciale de sécurité sociale"), base=r["brut_majore"],
                            montant=r["csss"], signe="-"))

        # ---- ATN (non payés en argent)
        if r["atn_total"]:
            lignes.append(ligne(_("Avantages de toute nature (non payés en argent)"), montant=r["atn_total"], signe="-"))

        prime = r["treizieme_mois"]
        lignes.append(ligne(_("Net du salaire"), montant=(r["net"] - ((r["double_pecule"] or {}).get("net") or z)
                                                         - ((prime or {}).get("net") or z)), style="total"))

        # ---- Double pécule de vacances
        pecule = r["double_pecule"]
        if pecule:
            brut_mensuel = (r["brut_base"])
            lignes.append(ligne(_("Double pécule de vacances brut"), base=brut_mensuel,
                                taux=(DOUBLE_PECULE_TAUX * 100).quantize(Decimal("0.01")), montant=pecule["brut"], signe="+"))
            lignes.append(ligne(_("ONSS sur double pécule (sur %(p)s %% du brut mensuel)") % {"p": int(DOUBLE_PECULE_PART_ONSS * 100)},
                                base=(brut_mensuel * DOUBLE_PECULE_PART_ONSS).quantize(Decimal("0.01")),
                                taux=TAUX_ONSS_TRAVAILLEUR, montant=pecule["onss"], signe="-"))
            base_pp = pecule["brut"] - pecule["onss"]
            lignes.append(ligne(_("Précompte sur double pécule"), base=base_pp,
                                taux=((pecule["precompte"] / base_pp * 100).quantize(Decimal("0.01")) if base_pp else None),
                                montant=pecule["precompte"], signe="-"))
            lignes.append(ligne(_("Double pécule net"), montant=pecule["net"], style="sous-total"))

        # ---- Prime de fin d'année (13e mois)
        if prime:
            lignes.append(ligne(_("Prime de fin d'année (13e mois) brute – %(m)s / 12 mois") % {"m": prime["mois"]},
                                base=prime["reference"], montant=prime["brut"], signe="+"))
            if self.statut_travailleur == "ouvrier":
                lignes.append(ligne(_("Prime soumise à l'ONSS (ouvrier : 108 %)"), base=prime["brut"],
                                    taux=(COEF_BRUT_MAJORE_OUVRIER * 100).quantize(Decimal("0.01")),
                                    montant=prime["base_onss"], style="info"))
            lignes.append(ligne(_("ONSS sur la prime de fin d'année"), base=prime["base_onss"],
                                taux=TAUX_ONSS_TRAVAILLEUR, montant=prime["onss"], signe="-"))
            lignes.append(ligne(_("Précompte sur la prime (allocation exceptionnelle)"), base=prime["brut"] - prime["onss"],
                                taux=prime["taux_precompte"], montant=prime["precompte"], signe="-"))
            lignes.append(ligne(_("Prime de fin d'année nette"), montant=prime["net"], style="sous-total"))

        # ---- Congés payés (informations, pas de montant ajouté au net)
        conges = r["conges"]
        if conges["jours_pris"] or self.conges_jours_droit is not None:
            lignes.append(ligne(_("Vacances : droit annuel"), montant=conges["droit"], style="info", unite="j"))
            lignes.append(ligne(_("Vacances : jours pris ce mois"), montant=conges["jours_pris"], style="info", unite="j"))
            if self.conges_jours_solde is not None:
                lignes.append(ligne(_("Vacances : solde en fin de mois"), montant=self.conges_jours_solde, style="info", unite="j"))
            if conges["simple_pecule"]:
                lignes.append(ligne(_("Simple pécule des jours de vacances (compris dans le salaire)"),
                                    base=conges["jours_pris"], taux=conges["salaire_journalier"], unite_taux="€/j",
                                    montant=conges["simple_pecule"], style="info"))
        if conges["pecule_ouvrier_annuel"]:
            lignes.append(ligne(_("Pécule de vacances ouvrier estimé (annuel, payé par la caisse de vacances)"),
                                taux=PECULE_OUVRIER_TAUX, montant=conges["pecule_ouvrier_annuel"], style="info"))

        return {"lignes": lignes, "net": r["net"], "resultat": r}

    def _fiche_dirigeant(self, r, ligne):
        from decimal import Decimal
        z = Decimal("0")
        lignes = [
            ligne(_("Rémunération brute annuelle"), montant=r["remuneration_annuelle"], style="info"),
            ligne(_("Rémunération mensuelle (1/12)"), montant=r["brut"], signe="+"),
        ]
        if r["atn_voiture"]:
            lignes.append(ligne(_("Avantage de toute nature – voiture de société"), montant=r["atn_voiture"], signe="+"))
        if r["atn_total"] - r["atn_voiture"]:
            lignes.append(ligne(_("Autres avantages de toute nature"), montant=r["atn_total"] - r["atn_voiture"], signe="+"))
        if not r["cotisations_prises_en_charge"] and r["cotisations_sociales"]:
            lignes.append(ligne(_("Cotisations sociales d'indépendant déductibles (estimation)"),
                                montant=r["cotisations_sociales"], signe="-", style="info"))
        lignes.append(ligne(_("Rémunération imposable"), montant=r["imposable"], style="total"))
        lignes.append(ligne(_("Précompte professionnel (dirigeant)"), base=r["imposable"],
                            taux=r["taux_precompte"], montant=r["precompte"], signe="-"))
        if r["atn_total"]:
            lignes.append(ligne(_("Avantages de toute nature (non payés en argent)"), montant=r["atn_total"], signe="-"))
        bonus = r.get("bonus")
        net_remuneration = r["net"] - ((bonus or {}).get("net") or z)
        lignes.append(ligne(_("Net de la rémunération"), montant=net_remuneration, style="total"))
        if bonus:
            lignes.append(ligne(_("Chiffre d'affaires annuel HTVA"), montant=bonus["chiffre_affaires"], style="info"))
            if bonus["paye"]:
                lignes.append(ligne(_("Bonus sur le chiffre d'affaires"), base=bonus["chiffre_affaires"],
                                    taux=bonus["taux"], montant=bonus["brut"], signe="+"))
                lignes.append(ligne(_("Précompte sur le bonus (allocation exceptionnelle)"), base=bonus["brut"],
                                    taux=bonus["taux_precompte"], montant=bonus["precompte"], signe="-"))
                lignes.append(ligne(_("Bonus net"), montant=bonus["net"], style="sous-total"))
            else:
                lignes.append(ligne(_("Bonus sur le chiffre d'affaires (non payé ce mois)"), base=bonus["chiffre_affaires"],
                                    taux=bonus["taux"], montant=bonus["brut_annuel"], style="info"))
        if r["cotisations_sociales"]:
            lignes.append(ligne(
                _("Cotisations sociales d'indépendant (payées par la société)") if r["cotisations_prises_en_charge"]
                else _("Cotisations sociales d'indépendant à payer par le dirigeant (estimation)"),
                montant=r["cotisations_sociales"], style="info"))
        return {"lignes": lignes, "net": r["net"], "resultat": r}

    # -------------------------
    # COMPTABILITÉ
    # -------------------------
    @property
    def net_salaire(self):
        """Net du salaire du mois, hors double pécule et prime de fin d'année."""
        from decimal import Decimal
        return ((self.salaire_net_mois or Decimal("0")) - (self.double_pecule_net or Decimal("0"))
                - (self.treizieme_mois_net or Decimal("0")) - (self.dirigeant_bonus_net or Decimal("0")))

    @property
    def net_a_payer(self):
        from decimal import Decimal
        return self.salaire_net_mois or Decimal("0")

    @property
    def est_paye(self):
        return self.date_paiement is not None

    def ecritures_comptables(self, avec_paiement=True):
        from decimal import Decimal
        from .paie_belgique import ecritures_paie

        z = Decimal("0")
        if self.est_paie_nationale and not self.est_paie_allemande:
            # France, Royaume-Uni, États-Unis : dettes ventilées par organisme (détail du calcul)
            detail = self.de_detail_cotisations or {}
            par_organisme = detail.get("par_organisme")
            if not par_organisme and self.salaire_brut_mensuel:
                par_organisme = self._json((self._resultat_calcul() or {}).get("par_organisme") or {})
            brut = (self.salaire_brut_mensuel or z) + (self.montant_heures_sup or z)
            if detail.get("brut"):
                brut = Decimal(str(detail["brut"]))
            return self.moteur_paie.ecritures_paie(
                self.statut_travailleur,
                brut,
                par_organisme=par_organisme or {},
                impots=(self.montant_precompte or z) + (self.montant_autres_impots or z),
                net_salaire=self.net_salaire,
                date_paiement=self.date_paiement if avec_paiement else None,
            )
        if self.est_paie_allemande:
            from .paie_allemagne import ecritures_paie as ecritures_paie_de
            pauschsteuer = Decimal(str((self.de_detail_cotisations or {}).get("pauschsteuer") or 0))
            return ecritures_paie_de(
                self.statut_travailleur,
                (self.salaire_brut_mensuel or z) + (self.montant_heures_sup or z),
                cotisations_patronales=self.cotisations_patronales or z,
                sv_an=self.montant_onss or z,
                impots=(self.montant_precompte or z) + (self.montant_soli or z) + (self.montant_kirchensteuer or z),
                pauschsteuer=pauschsteuer,
                net_salaire=self.net_salaire,
                date_paiement=self.date_paiement if avec_paiement else None,
            )
        pecule = None
        if self.double_pecule_brut:
            pecule = {
                "brut": self.double_pecule_brut,
                "onss": self.double_pecule_onss or z,
                "precompte": self.double_pecule_precompte or z,
                "net": self.double_pecule_net or z,
            }
        brut = (self.salaire_brut_mensuel or z) + (self.montant_heures_sup or z)
        return ecritures_paie(
            self.statut_travailleur,
            brut,
            cotisations_patronales=self.cotisations_patronales or z,
            cotisation_co2=self.cotisation_co2 or z,
            cotisations_vacances=self.cotisations_vacances or z,
            onss=self.montant_onss or z,
            csss=self.csss or z,
            precompte=self.montant_precompte or z,
            net_salaire=self.net_salaire,
            double_pecule=pecule,
            date_paiement=self.date_paiement if avec_paiement else None,
            treizieme_mois={
                "brut": self.treizieme_mois_brut,
                "onss": self.treizieme_mois_onss or z,
                "precompte": self.treizieme_mois_precompte or z,
                "net": self.treizieme_mois_net or z,
            } if self.treizieme_mois_brut else None,
            bonus_dirigeant={
                "brut": self.dirigeant_bonus_brut,
                "precompte": self.dirigeant_bonus_precompte or z,
                "net": self.dirigeant_bonus_net or z,
            } if self.dirigeant_bonus_brut else None,
            cotisations_independant=(self.dirigeant_cotisations_sociales or z)
            if self.statut_travailleur == "dirigeant" and self.dirigeant_cotisations_prises_en_charge else z,
            aides_emploi=self.aides_emploi_total or z,
        )

    def ecritures_comptables_nationales(self, avec_paiement=True):
        """Écritures dans le plan comptable du pays de la société (SKR03, PCG, nominal codes UK, US GAAP)."""
        from compta.plans_comptables import convertir_ecritures, plan_du_pays
        lignes = self.ecritures_comptables(avec_paiement=avec_paiement)
        pays = self.pays_paie
        return convertir_ecritures(lignes, pays) if plan_du_pays(pays) else lignes

    def save(self, *args, **kwargs):
        self.calculer()
        super().save(*args, **kwargs)

    class Meta:
        unique_together = ("utilisateur", "mois", "annee")
        ordering = ["-annee", "-mois"]
        verbose_name = _("Paie utilisateur")
        verbose_name_plural = _("Paies utilisateurs")

    def __str__(self):
        return f"{self.utilisateur} - {self.mois}/{self.annee}"