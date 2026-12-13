import re

from django import forms
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from django_tenants.utils import get_public_schema_name

from core.etats_us import ETATS_US
from maintenance.choices import TVAConfig
from societe.models import Domain, Societe
from .models import Utilisateur

SCHEMAS_RESERVES = {"public", "information_schema", "pg_catalog", "pg_toast", "tenant", "admin", "static", "media"}


from .mot_de_passe import ComplexiteValidator, verifier_confirmation, widget_confirmation, widget_nouveau  # noqa: E402


class ModulesTenantMixin:
    """Profil (garage, flotte, particulier…) et cases des modules activés (societe/modules.py)."""

    def ajouter_champs_modules(self, actifs=None):
        from societe import modules as M
        actifs = M.TOUS if actifs is None else actifs
        self.fields["profil"] = forms.ChoiceField(
            label=_("Profil"), choices=M.choix_profils(), required=False, initial=M.profil_de(actifs),
            help_text=_("Coche les modules usuels du profil ; la sélection reste modifiable."),
        )
        self.fields["modules"] = forms.MultipleChoiceField(
            label=_("Modules activés"), choices=M.choix_modules(), required=False, initial=list(actifs),
            widget=forms.CheckboxSelectMultiple,
            help_text=_("Le socle (véhicules, maintenances, agenda, utilisateurs) est toujours actif."),
        )

    def modules_choisis(self):
        from societe.modules import normaliser
        return normaliser(self.cleaned_data.get("modules") or [])

    def modules_infos(self):
        """[(case, description, dépendances)] pour l'affichage des cases."""
        from societe.modules import DEPENDANCES, MODULES
        infos = []
        for case in self["modules"]:
            code = case.data["value"]
            requis = [str(MODULES[r][0]) for r in DEPENDANCES.get(code, [])]
            infos.append((case, MODULES[code][1], ", ".join(requis)))
        return infos

    def profils_js(self):
        from societe.modules import PROFILS
        return {code: list(mods) for code, (_l, mods) in PROFILS.items()}


def verifier_statut(form, cleaned, code_pays):
    """Statut d'indépendant (comptabilité simplifiée belge) : Belgique uniquement."""
    if cleaned.get("statut") == Societe.Statut.INDEPENDANT and code_pays != "BE":
        form.add_error("statut", _("Le statut d'indépendant (comptabilité simplifiée) n'est disponible que pour "
                                   "la Belgique."))


def verifier_etat(form, cleaned, code_pays):
    """États-Unis : l'État est obligatoire ; ailleurs, il est vidé."""
    if code_pays == "US":
        if not cleaned.get("etat"):
            form.add_error("etat", _("Choisissez l'État de la société (États-Unis)."))
    else:
        cleaned["etat"] = ""


class TenantCreationForm(ModulesTenantMixin, forms.Form):
    # ---------------- Société
    nom = forms.CharField(label=_("Nom de la société"), max_length=100)
    directeur = forms.CharField(label=_("Directeur"), max_length=100)
    numero_tva = forms.CharField(
        label=_("Numéro de TVA"), max_length=20,
        help_text=_("États-Unis : numéro d'employeur fédéral (EIN, ex. 12-3456789)."),
    )
    numero_tel = forms.CharField(label=_("Numéro de téléphone"), max_length=30, required=False)
    iban = forms.CharField(label=_("IBAN"), max_length=34, required=False)
    site = forms.URLField(label=_("Site internet"), required=False)
    pays = forms.ChoiceField(
        label=_("Pays"), choices=TVAConfig.PAYS_SOCIETE_CHOICES, initial=TVAConfig.DEFAULT_PAYS,
        help_text=_("Pays d'établissement : TVA (taux, déclaration), factures / Peppol, paiements, comptabilité."),
    )
    etat = forms.ChoiceField(
        label=_("État"), choices=[("", "---------")] + ETATS_US, required=False,
        help_text=_("États-Unis : État d'établissement (sales tax de l'État, comptabilité)."),
    )
    statut = forms.ChoiceField(
        label=_("Statut"), choices=Societe.Statut.choices, initial=Societe.Statut.SOCIETE,
        help_text=_("Société : comptabilité en partie double et bilan. Indépendant (personne physique, Belgique) : "
                    "comptabilité simplifiée, résultat de l'indépendant, cotisations sociales et IPP estimés."),
    )

    # ---------------- Tenant
    schema_name = forms.CharField(
        label=_("Nom du schéma (identifiant du tenant)"), max_length=63, required=False,
        help_text=_("Lettres minuscules, chiffres et _ uniquement. Laissez vide pour le générer depuis le nom. "
                    "Il apparaît dans l'adresse : /tenant/<schéma>/"),
    )
    max_utilisateurs = forms.IntegerField(label=_("Nombre maximum d'utilisateurs"), min_value=1, initial=3)
    paid_until = forms.DateField(
        label=_("Abonnement payé jusqu'au"), required=False,
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )
    on_trial = forms.BooleanField(label=_("Période d'essai"), required=False, initial=True)

    # ---------------- Adresse
    rue = forms.CharField(label=_("Rue"), max_length=255)
    numero = forms.CharField(label=_("Numéro"), max_length=10)
    boite = forms.CharField(label=_("Boite"), max_length=10, required=False)
    code_postal = forms.CharField(label=_("Code postal"), max_length=10)
    ville = forms.CharField(label=_("Ville"), max_length=100)

    # ---------------- Premier utilisateur (direction)
    admin_prenom = forms.CharField(label=_("Prénom"), max_length=100, required=False)
    admin_nom = forms.CharField(label=_("Nom"), max_length=100, required=False)
    admin_email = forms.EmailField(label=_("Email"), required=False)
    admin_password = forms.CharField(
        label=_("Mot de passe"), required=False, strip=False,
        widget=widget_nouveau(),
        help_text=ComplexiteValidator().get_help_text(),
    )
    admin_password_confirmation = forms.CharField(
        label=_("Confirmer le mot de passe"), required=False, strip=False,
        widget=widget_confirmation(),
    )

    SECTIONS = [
        (_("Société"), ["nom", "directeur", "statut", "pays", "etat", "numero_tva", "numero_tel", "iban", "site"]),
        (_("Tenant"), ["schema_name", "max_utilisateurs", "paid_until", "on_trial"]),
        (_("Adresse"), ["rue", "numero", "boite", "code_postal", "ville"]),
        (_("Premier utilisateur (direction) – facultatif"), ["admin_prenom", "admin_nom", "admin_email", "admin_password",
                                                                 "admin_password_confirmation"]),
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ajouter_champs_modules()

    def sections(self):
        return [(titre, [self[n] for n in noms]) for titre, noms in self.SECTIONS]

    def clean_nom(self):
        nom = self.cleaned_data["nom"].strip()
        if Societe.objects.filter(nom__iexact=nom).exists():
            raise forms.ValidationError(_("Une société porte déjà ce nom."))
        return nom

    def clean_numero_tva(self):
        tva = self.cleaned_data["numero_tva"].replace(" ", "").replace(".", "").upper()
        if Societe.objects.filter(numero_tva__iexact=tva).exists():
            raise forms.ValidationError(_("Ce numéro de TVA est déjà utilisé."))
        return tva

    def clean_iban(self):
        from core.iban import nettoyer_iban_formulaire
        return nettoyer_iban_formulaire(self.cleaned_data.get("iban")) or ""

    def clean_admin_email(self):
        email = (self.cleaned_data.get("admin_email") or "").strip().lower()
        if email and Utilisateur.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(_("Un utilisateur utilise déjà cet email."))
        return email

    def clean(self):
        cleaned = super().clean()
        nom = cleaned.get("nom")

        # Pays : pays de la société et de son adresse
        code_pays = cleaned.get("pays") or TVAConfig.DEFAULT_PAYS
        cleaned["code_pays"] = code_pays
        cleaned["pays_nom"] = str(dict(TVAConfig.PAYS_SOCIETE_CHOICES).get(code_pays, code_pays))
        verifier_etat(self, cleaned, code_pays)
        verifier_statut(self, cleaned, code_pays)

        # Schéma : saisi ou généré depuis le nom
        schema = (cleaned.get("schema_name") or "").strip().lower()
        if not schema and nom:
            schema = slugify(nom).replace("-", "_")
        if schema:
            if not re.fullmatch(r"[a-z][a-z0-9_]{1,62}", schema):
                self.add_error("schema_name", _(
                    "Le schéma doit commencer par une lettre et ne contenir que des minuscules, chiffres et _."))
            elif schema in SCHEMAS_RESERVES or schema.startswith("pg_") or schema == get_public_schema_name():
                self.add_error("schema_name", _("Ce nom de schéma est réservé."))
            elif Societe.objects.filter(schema_name=schema).exists() or Domain.objects.filter(domain=schema).exists():
                self.add_error("schema_name", _("Ce schéma existe déjà."))
        cleaned["schema_name"] = schema

        # Slug unique
        if nom:
            base = slugify(nom) or schema
            slug, i = base, 1
            while Societe.objects.filter(slug=slug).exists():
                i += 1
                slug = f"{base}-{i}"
            cleaned["slug"] = slug

        # Premier utilisateur : tout ou rien
        champs_admin = ["admin_prenom", "admin_nom", "admin_email", "admin_password"]
        remplis = [c for c in champs_admin if cleaned.get(c)]
        if remplis and len(remplis) < len(champs_admin):
            for c in champs_admin:
                if not cleaned.get(c):
                    self.add_error(c, _("Obligatoire pour créer le premier utilisateur."))
        if cleaned.get("admin_password"):
            verifier_confirmation(
                self, "admin_password", "admin_password_confirmation",
                Utilisateur(email=cleaned.get("admin_email"), nom=cleaned.get("admin_nom") or "",
                            prenom=cleaned.get("admin_prenom") or ""),
            )
        return cleaned


class TenantModificationForm(ModulesTenantMixin, forms.ModelForm):
    class Meta:
        model = Societe
        fields = ["nom", "directeur", "statut", "pays", "etat", "numero_tva", "numero_tel", "iban", "site",
                  "max_utilisateurs", "paid_until", "on_trial"]
        widgets = {"paid_until": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}
        help_texts = {
            "pays": _("Changer de pays modifie la TVA par défaut (taux, déclaration), les factures / Peppol et les "
                      "plafonds de paiement en espèces. Les documents déjà émis ne sont pas recalculés."),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ajouter_champs_modules(self.instance.modules if self.instance.pk else None)

    def save(self, commit=True):
        self.instance.modules = self.modules_choisis()
        return super().save(commit)

    def sections(self):
        return [
            (_("Société"), [self[n] for n in ["nom", "directeur", "statut", "pays", "etat", "numero_tva", "numero_tel", "iban", "site"]]),
            (_("Tenant"), [self[n] for n in ["max_utilisateurs", "paid_until", "on_trial"]]),
        ]

    def clean_iban(self):
        from core.iban import nettoyer_iban_formulaire
        return nettoyer_iban_formulaire(self.cleaned_data.get("iban")) or ""

    def clean(self):
        cleaned = super().clean()
        verifier_etat(self, cleaned, cleaned.get("pays"))
        verifier_statut(self, cleaned, cleaned.get("pays"))
        return cleaned
