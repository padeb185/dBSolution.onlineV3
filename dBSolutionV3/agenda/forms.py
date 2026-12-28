import unicodedata

from django import forms
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from maintenance.models import Maintenance
from voiture.voiture_exemplaire.models import VoitureExemplaire

from .models import AgendaTache

ROLES_TECHNICIENS = ["mecanicien", "apprenti", "apprentis", "magasinier", "chef_mecanicien", "chef_atelier", "direction"]


def cle_alphabetique(texte):
    """Clé de tri insensible à la casse et aux accents (« Éclairage » avec les E)."""
    texte = unicodedata.normalize("NFKD", str(texte))
    return "".join(c for c in texte if not unicodedata.combining(c)).casefold()


class AgendaTacheForm(forms.ModelForm):
    class Meta:
        model = AgendaTache
        fields = [
            "date",
            "date_fin",
            "creneau",
            "heure_debut",
            "heure_fin",
            "type_maintenance",
            "client",
            "voiture_exemplaire",
            "technicien",
            "tag",
            "statut",
            "prete_pour",
            "remarques",
        ]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "date_fin": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "heure_debut": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "heure_fin": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "creneau": forms.RadioSelect,
            "remarques": forms.Textarea(attrs={"rows": 3}),
        }

    # Nouveau client (si absent de la liste) : créé à l'enregistrement
    nouveau_client_prenom = forms.CharField(label=_("Prénom du nouveau client"), max_length=50, required=False)
    nouveau_client_nom = forms.CharField(label=_("Nom du nouveau client"), max_length=50, required=False)
    nouveau_client_telephone = forms.CharField(label=_("Téléphone du nouveau client"), max_length=20, required=False)
    nouveau_client_email = forms.EmailField(label=_("Email du nouveau client"), required=False)

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        societe = getattr(user, "societe", None)
        self.societe = societe
        # Ordre : client, nouveau client, puis véhicule
        ordre = ["date", "date_fin", "creneau", "heure_debut", "heure_fin", "type_maintenance", "client", "nouveau_client_prenom", "nouveau_client_nom",
                 "nouveau_client_telephone", "nouveau_client_email", "voiture_exemplaire"]
        self.order_fields(ordre + [n for n in self.fields if n not in ordre])

        from client_particulier.models import ClientParticulier
        self.fields["client"].queryset = ClientParticulier.objects.filter(societe=societe).order_by("nom", "prenom")
        self.fields["client"].empty_label = _("— Client du véhicule, ou nouveau client ci-dessous —")
        self.fields["client"].help_text = _("Client existant. Absent de la liste : remplissez « nouveau client ».")

        # Véhicules de la société (avec ou sans client)
        self.fields["voiture_exemplaire"].queryset = (
            VoitureExemplaire.objects.filter(
                Q(client__societe=societe) | Q(client__isnull=True, societe=societe)
            )
            .select_related("voiture_marque", "voiture_modele")
            .order_by(
                "voiture_marque__nom_marque",
                "voiture_modele__nom_modele",
                "immatriculation",
            )
        )

        # Techniciens actifs de la société
        self.fields["technicien"].queryset = (
            get_user_model()
            .objects.filter(societe=societe, is_active=True, role__in=ROLES_TECHNICIENS)
            .order_by("nom", "prenom")
        )
        self.fields["technicien"].label_from_instance = lambda u: f"{u.prenom} {u.nom}"
        # Véhicule facultatif (renseigné plus tard) ; liste filtrée par client côté navigateur
        self.fields["voiture_exemplaire"].required = False
        self.fields["voiture_exemplaire"].empty_label = _("— Véhicule renseigné plus tard —")
        self.vehicules_client = {str(v.pk): str(v.client_id or "") for v in self.fields["voiture_exemplaire"].queryset}

        # Maintenances triées par ordre alphabétique (libellé traduit), choix vide en tête
        choix = list(self.fields["type_maintenance"].choices)
        vides = [c for c in choix if c[0] in ("", None)]
        autres = sorted((c for c in choix if c[0] not in ("", None)), key=lambda c: cle_alphabetique(c[1]))
        self.fields["type_maintenance"].choices = vides + autres

        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "input")

    def clean(self):
        cleaned = super().clean()
        # Période et créneau horaire
        debut, fin = cleaned.get("date"), cleaned.get("date_fin")
        if debut and fin:
            if fin < debut:
                self.add_error("date_fin", _("La date de fin doit suivre la date de début."))
            elif fin == debut:
                cleaned["date_fin"] = None
        if cleaned.get("creneau") == AgendaTache.Creneau.HORAIRE:
            h1, h2 = cleaned.get("heure_debut"), cleaned.get("heure_fin")
            if not h1:
                self.add_error("heure_debut", _("Indiquez l'heure de début du créneau."))
            if h1 and h2 and h2 <= h1 and not cleaned.get("date_fin"):
                self.add_error("heure_fin", _("L'heure de fin doit suivre l'heure de début."))
        else:
            cleaned["heure_debut"] = cleaned["heure_fin"] = None
        vehicule, client = cleaned.get("voiture_exemplaire"), cleaned.get("client")
        nouveau = (cleaned.get("nouveau_client_nom") or "").strip() or (cleaned.get("nouveau_client_prenom") or "").strip()
        if client and nouveau:
            self.add_error("nouveau_client_nom", _("Choisissez un client existant OU encodez un nouveau client, pas les deux."))
        if nouveau and not (cleaned.get("nouveau_client_nom") or "").strip():
            self.add_error("nouveau_client_nom", _("Indiquez le nom du nouveau client."))
        if not vehicule and not client and not nouveau:
            self.add_error("client", _("Indiquez au moins le client ou le véhicule."))
        if vehicule and client and vehicule.client_id and vehicule.client_id != client.pk:
            self.add_error("voiture_exemplaire", _("Ce véhicule appartient à un autre client."))
        # Véhicule d'un client : le client est repris du véhicule
        if vehicule and not client and not nouveau and vehicule.client_id:
            cleaned["client"] = vehicule.client
        # « Prête pour » n'a de sens que pour un checkup piste
        if cleaned.get("type_maintenance") != Maintenance.TypeMaintenance.CHECKUP_TRACK:
            cleaned["prete_pour"] = ""
        return cleaned

    def save(self, commit=True):
        tache = super().save(commit=False)
        c = self.cleaned_data
        if not tache.client_id and (c.get("nouveau_client_nom") or "").strip():
            from client_particulier.models import ClientParticulier
            tache.client = ClientParticulier.objects.create(
                societe=self.societe, nom=c["nouveau_client_nom"].strip(),
                prenom=(c.get("nouveau_client_prenom") or "").strip(),
                numero_telephone=(c.get("nouveau_client_telephone") or "").strip() or None,
                email=c.get("nouveau_client_email") or None)
        # Véhicule encore sans client : il est attribué au client du rendez-vous
        if tache.voiture_exemplaire_id and tache.client_id and not tache.voiture_exemplaire.client_id:
            type(tache.voiture_exemplaire).objects.filter(pk=tache.voiture_exemplaire_id).update(client=tache.client_id)
        if commit:
            tache.save()
        return tache


class AgendaTacheRapideForm(forms.ModelForm):
    """Modification en ligne depuis la page du jour : tag, statut, prête pour."""

    class Meta:
        model = AgendaTache
        fields = ["tag", "statut", "prete_pour"]


# =====================================================================
# AGENDA DES LOCATIONS
# =====================================================================
from .models import AgendaLocation  # noqa: E402


class AgendaLocationSortieForm(forms.ModelForm):
    class Meta:
        model = AgendaLocation
        fields = ["kilometrage_avant", "niveau_essence_depart", "remarques"]
        widgets = {
            "kilometrage_avant": forms.NumberInput(attrs={"min": 0, "inputmode": "numeric"}),
            "niveau_essence_depart": forms.RadioSelect,
            "remarques": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["kilometrage_avant"].required = True
        self.fields["niveau_essence_depart"].choices = AgendaLocation.NiveauEssence.choices
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "input")


class AgendaLocationRetourForm(forms.ModelForm):
    class Meta:
        model = AgendaLocation
        fields = [
            "kilometrage_avant", "kilometrage_apres", "tours_effectues", "controle_carrosserie", "bruit_moteur",
            "niveau_essence_retour", "tag_retour", "remarques",
        ]
        widgets = {
            "kilometrage_avant": forms.NumberInput(attrs={"min": 0, "inputmode": "numeric"}),
            "kilometrage_apres": forms.NumberInput(attrs={"min": 0, "inputmode": "numeric"}),
            "tours_effectues": forms.NumberInput(attrs={"min": 0, "inputmode": "numeric"}),
            "controle_carrosserie": forms.RadioSelect,
            "bruit_moteur": forms.RadioSelect,
            "niveau_essence_retour": forms.RadioSelect,
            "tag_retour": forms.RadioSelect,
            "remarques": forms.Textarea(attrs={"rows": 4}),
        }

    # Kilomètres supplémentaires : enregistrés sur la location
    km_supplementaires = forms.IntegerField(
        label=_("Kilomètres supplémentaires"), required=False, min_value=0,
        widget=forms.NumberInput(attrs={"min": 0, "inputmode": "numeric"}),
        help_text=_("Calculé automatiquement ; modifiable."),
    )
    prix_km_supplementaire = forms.DecimalField(
        label=_("Prix par kilomètre supplémentaire TVAC (€)"), required=False, min_value=0,
        max_digits=10, decimal_places=2, widget=forms.NumberInput(attrs={"step": "0.01", "min": 0}),
    )
    facturer_km_supplementaires = forms.BooleanField(
        label=_("Facturer les kilomètres supplémentaires"), required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        location = self.instance.location
        self.fields["km_supplementaires"].initial = (
            location.km_supplementaires if location.km_supplementaires is not None
            else self.instance.calcul_km_supplementaires["km"]
        )
        self.fields["prix_km_supplementaire"].initial = location.prix_km_supplementaire
        self.fields["facturer_km_supplementaires"].initial = location.facturer_km_supplementaires
        if location.type_location != "circuit" or not location.nombre_tours:
            del self.fields["tours_effectues"]
        # Pas de choix vide sur les boutons
        self.fields["controle_carrosserie"].choices = AgendaLocation.Controle.choices
        self.fields["bruit_moteur"].choices = AgendaLocation.Controle.choices
        self.fields["niveau_essence_retour"].choices = AgendaLocation.NiveauEssence.choices
        for nom in ("kilometrage_apres", "controle_carrosserie", "bruit_moteur", "niveau_essence_retour"):
            self.fields[nom].required = True
        # Au retour : jaune (à contrôler en atelier) ou rouge (problème)
        self.fields["tag_retour"].choices = [
            (Maintenance.Tag.JAUNE, Maintenance.Tag.JAUNE.label),
            (Maintenance.Tag.ROUGE, Maintenance.Tag.ROUGE.label),
        ]
        self.fields["tag_retour"].required = True
        if not self.initial.get("tag_retour"):
            self.initial["tag_retour"] = Maintenance.Tag.JAUNE
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "input")
        self.fields["facturer_km_supplementaires"].widget.attrs["class"] = "h-5 w-5"

    def clean(self):
        cleaned = super().clean()
        avant, apres = cleaned.get("kilometrage_avant"), cleaned.get("kilometrage_apres")
        if avant is not None and apres is not None and apres < avant:
            self.add_error("kilometrage_apres",
                           _("Le kilométrage après location ne peut pas être inférieur au kilométrage avant location."))
        if (cleaned.get("facturer_km_supplementaires") and cleaned.get("km_supplementaires")
                and cleaned.get("prix_km_supplementaire") in (None, "")):
            self.add_error("prix_km_supplementaire", _("Indiquez le prix par kilomètre supplémentaire."))
        # Un problème (carrosserie ou bruit moteur) impose le tag rouge
        if AgendaLocation.Controle.PROBLEME in (cleaned.get("controle_carrosserie"), cleaned.get("bruit_moteur")):
            cleaned["tag_retour"] = Maintenance.Tag.ROUGE
            if not (cleaned.get("remarques") or "").strip():
                self.add_error("remarques", _("Décrivez le problème constaté."))
        return cleaned
