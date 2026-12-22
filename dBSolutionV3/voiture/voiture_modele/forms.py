from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _, gettext_lazy
from .models import VoitureModele
from voiture.voiture_marque.models import VoitureMarque
from datetime import date


class VoitureModeleForm(forms.ModelForm):
    # 🔹 Choix pour les mois
    MOIS_CHOICES = [("", "—")] + [(i, str(i)) for i in range(1, 13)]

    # 🔹 Choix pour les années (1860 → année actuelle) — vide autorisé
    ANNEE_CHOICES = [("", "—")] + [(i, str(i)) for i in range(1860, date.today().year + 1)]

    mois_debut = forms.ChoiceField(
        label=gettext_lazy("Mois de début"),
        choices=MOIS_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        required=False,
    )
    mois_fin = forms.ChoiceField(
        label=gettext_lazy("Mois de fin"),
        choices=MOIS_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        required=False,
    )
    annee_debut = forms.ChoiceField(
        label=gettext_lazy("Année de début"),
        choices=ANNEE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        initial=2020,
        required=False,
    )
    annee_fin = forms.ChoiceField(
        label=gettext_lazy("Année de fin"),
        choices= ANNEE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        initial=2026,
        required=False,
    )

    class Meta:
        model = VoitureModele
        fields = [
            "voiture_marque",
            "nom_modele",
            "generation",
            "phase",
            "nom_variante",
            "nombre_portes",
            "nbre_places",
            "taille_reservoir",
            "capacite_batterie",
            "poids_kg",
            "co2_g_km",
            "co2_norme",
            "mois_debut",
            "annee_debut",
            "mois_fin",
            "annee_fin",
        ]

        labels = {
            "voiture_marque": gettext_lazy("Marque"),
            "nom_modele": gettext_lazy("Modèle"),
            "generation": gettext_lazy("Génération"),
            "phase": gettext_lazy("Phase"),
            "nom_variante": gettext_lazy("Variante"),
            "nombre_portes": gettext_lazy("Nombre de portes"),
            "nbre_places": gettext_lazy("Nombre de places"),
            "taille_reservoir": gettext_lazy("Taille du réservoir en litres"),
            "capacite_batterie": gettext_lazy("Capacité de la batterie en kWh"),
            "poids_kg": gettext_lazy("Poids (kg)"),
            "co2_g_km": gettext_lazy("Émissions CO2 (g/km)"),
            "co2_norme": gettext_lazy("Norme du CO2"),
        }
        help_texts = {
            "generation": gettext_lazy("Code génération / châssis (ex. R50, E46, Mk2)"),
            "phase": gettext_lazy("Phase de production (ex. 1, 2, 3, Facelift, LCI)"),
            "taille_reservoir": gettext_lazy("En litres"),
            "capacite_batterie": gettext_lazy("Capacité batterie en kWh"),
        }

        widgets = {
            "voiture_marque": forms.Select(attrs={"class": "form-select"}),
            "nom_modele": forms.TextInput(attrs={"class": "form-control"}),
            "generation": forms.TextInput(attrs={"class": "form-control", "placeholder": "R50, E46, Mk2…"}),
            "phase": forms.TextInput(attrs={"class": "form-control", "placeholder": "1, 2, Facelift…"}),
            "nom_variante": forms.TextInput(attrs={"class": "form-control"}),
            "nombre_portes": forms.Select(attrs={"class": "form-select"}),
            "nbre_places": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "taille_reservoir": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "capacite_batterie": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "poids_kg": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "co2_g_km": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 1000}),
            "co2_norme": forms.Select(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        # 🔒 Filtrer les marques par société
        if self.user and hasattr(self.user, "societe"):
            self.fields["voiture_marque"].queryset = VoitureMarque.objects.filter(
                societe=self.user.societe
            )
        else:
            self.fields["voiture_marque"].queryset = VoitureMarque.objects.none()

        # Libellés des portes traduits dans la langue de l'utilisateur
        self.fields["nombre_portes"].choices = [("", "—")] + [
            (valeur, _("%(n)s portes") % {"n": valeur}) for valeur, _libelle in VoitureModele._meta.get_field("nombre_portes").choices
        ]

        # Batterie optionnelle
        self.fields["capacite_batterie"].required = False
        self.fields["poids_kg"].required = False
        self.fields["co2_g_km"].required = False
        self.fields["co2_norme"].required = False

        # Marque obligatoire
        self.fields["voiture_marque"].required = True

    def save(self, commit=True):
        instance = super().save(commit=False)

        # Assigner le tenant
        if self.user and hasattr(self.user, "societe"):
            instance.societe = self.user.societe

        # Assurer que la marque est assignée
        if not instance.voiture_marque:
            instance.voiture_marque = self.cleaned_data.get("voiture_marque")

        if commit:
            instance.save()

        return instance


    def clean_mois_debut(self):
        mois = self.cleaned_data.get("mois_debut")
        if not mois:
            return None
        if mois is not None:
            mois = int(mois)
            if not (1 <= mois <= 12):
                raise ValidationError(_("Le mois de début doit être compris entre 1 et 12."))
        return mois



    def clean_mois_fin(self):
        mois = self.cleaned_data.get("mois_fin")

        if not mois:
            return None

        mois = int(mois)

        if not 1 <= mois <= 12:
            raise ValidationError(
                _("Le mois de fin doit être compris entre 1 et 12.")
            )

        return mois



    def clean_annee_debut(self):
        annee = self.cleaned_data.get("annee_debut")
        if not annee:
            return None
        if annee:
            annee = int(annee)
            annee_actuelle = date.today().year
            if not (1860 <= annee <= annee_actuelle):
                raise ValidationError(
                    _("L’année de début doit être comprise entre 1860 et %(annee)s."),
                    params={"annee": annee_actuelle},
                )
        return annee

    def clean_annee_fin(self):
        annee_fin = self.cleaned_data.get("annee_fin")

        if not annee_fin:
            return None

        annee_fin = int(annee_fin)

        annee_actuelle = date.today().year

        if not 1860 <= annee_fin <= annee_actuelle:
            raise ValidationError(
                _("L’année de fin doit être comprise entre 1860 et %(annee)s."),
                params={"annee": annee_actuelle},
            )

        return annee_fin

    def clean(self):
        cleaned_data = super().clean()

        annee_debut = cleaned_data.get("annee_debut")
        annee_fin = cleaned_data.get("annee_fin")
        mois_debut = cleaned_data.get("mois_debut")
        mois_fin = cleaned_data.get("mois_fin")

        # ==========================================
        # PAS D'ANNÉE DE FIN = TOUJOURS EN PRODUCTION
        # ==========================================
        if annee_fin is None:
            cleaned_data["mois_fin"] = None
            return cleaned_data

        # ==========================================
        # ANNÉE DE FIN PRÉSENTE
        # ==========================================
        if annee_debut is not None:

            if annee_fin < annee_debut:
                self.add_error(
                    "annee_fin",
                    _("L’année de fin doit être supérieure ou égale à l’année de début.")
                )

            elif (
                    annee_fin == annee_debut
                    and mois_debut is not None
                    and mois_fin is not None
                    and mois_fin < mois_debut
            ):
                self.add_error(
                    "mois_fin",
                    _("Le mois de fin doit être supérieur ou égal au mois de début.")
                )

        return cleaned_data