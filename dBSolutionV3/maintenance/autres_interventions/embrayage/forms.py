from django import forms
from maintenance.obligatoires import ChampsObligatoiresMaintenanceMixin
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from maindoeuvre.models import MainDoeuvre
from maintenance.autres_interventions.embrayage.models import Embrayage
from maintenance.choices import RouesSerrageEtat


class EmbrayageForm(ChampsObligatoiresMaintenanceMixin, forms.ModelForm):
    temps_heures = forms.IntegerField(required=False, min_value=0)
    temps_minutes = forms.IntegerField(required=False, min_value=0, max_value=59)

    kilometrage_variation = forms.IntegerField(
        required=False,
        label=_("Variation du kilométrage"),
        widget=forms.NumberInput(
            attrs={
                "readonly": "readonly",
                "class": "input",
            }
        ),
    )

    class Meta:
        model = Embrayage
        exclude = {
            "boite_liee",
            "kilometres_boite_rollback",
            "kilometres_moteur_rollback",
            "kilometres_embrayage_rollback",
            "kilometres_boite",
            "kilometres_moteur",
            "kilometres_embrayage",
            "kilometrage_embrayage",
            "type_embrayage_boite",
        }
        widgets = {
            'maintenance': forms.HiddenInput(),
            'remarques': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': _("Ajoutez des remarques ici...")
            }),
            "kilometres_chassis": forms.NumberInput(
                attrs={
                    "readonly": "readonly",
                    "class": "bg-gray-100 cursor-not-allowed",
                }
            ),

        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        self.exemplaire = kwargs.pop('exemplaire', None)
        type_embrayage = kwargs.pop('type_embrayage', None)
        super().__init__(*args, **kwargs)

        # Boîte automatique / robotisée / manuelle : seules les pièces de ce type d'embrayage sont proposées
        # (les champs retirés gardent la valeur de l'instance)
        from .type_boite import champ_masque
        type_embrayage = type_embrayage or getattr(self.instance, "type_embrayage_boite", None)
        for nom in list(self.fields):
            if champ_masque(nom, type_embrayage):
                del self.fields[nom]

        # =========================
        # VARIATION KILOMÉTRAGE
        # =========================
        if "kilometrage_variation" in self.fields:

            variation = 0

            if (
                    self.instance
                    and self.instance.pk
                    and self.instance.kilometres_remplacement_embrayage is not None
                    and self.exemplaire
                    and self.exemplaire.kilometres_chassis is not None
            ):
                variation = (
                        self.instance.kilometres_remplacement_embrayage
                        - self.exemplaire.kilometres_chassis
                )

            self.fields["kilometrage_variation"].initial = variation

        # -------- MAIN D'ŒUVRE QUERYSET --------
        if "main_oeuvre" in self.fields:
            self.fields["main_oeuvre"].queryset = MainDoeuvre.objects.select_related(
                "utilisateur"
            ).filter(utilisateur__is_active=True)

            self.fields["main_oeuvre"].widget.attrs.update({
                "class": "input"
            })

        if self.instance and self.instance.main_oeuvre:
            mo = self.instance.main_oeuvre

            self.fields["temps_heures"].initial = mo.heures
            self.fields["temps_minutes"].initial = mo.minutes

            if "taux_horaire" in self.fields:
                self.fields["taux_horaire"].initial = mo.taux_horaire


        # ✅ initialisation date seulement si le champ existe
        if "date" in self.fields and self.instance and self.instance.pk and self.instance.date:
            local_dt = timezone.localtime(self.instance.date)
            self.fields['date'].initial = local_dt.strftime('%Y-%m-%d %H:%M:%S')

        # Initialiser les champs technicien et société si présents
        if self.user:
            if "tech_technicien" in self.fields:
                self.fields["tech_technicien"].initial = self.user
                self.fields["tech_technicien"].disabled = True

            if "tech_societe" in self.fields:
                self.fields["tech_societe"].initial = self.user.societe
                self.fields["tech_societe"].disabled = True

                # Initialiser prix et quantite si les champs existent
        for f in ["prix", "quantite"]:
            if f in self.fields:
                self.fields[f].initial = 0
                self.fields[f].required = False

    def clean(self):
        cleaned = super().clean()

        h = cleaned.get("temps_heures") or 0
        m = cleaned.get("temps_minutes") or 0

        if m >= 60:
            raise ValidationError("Les minutes ne peuvent pas dépasser 59.")

        return cleaned

    def clean_kilometres_remplacement_embrayage(self):
        km = self.cleaned_data.get("kilometres_remplacement_embrayage")

        if km is not None:
            if self.instance and self.instance.pk:
                minimum = self.instance.kilometres_chassis or 0  # châssis avant l'intervention
            elif self.exemplaire:
                minimum = self.exemplaire.kilometres_chassis or 0  # création
            else:
                minimum = 0

            if km < minimum:
                raise ValidationError("Le kilométrage ne peut pas diminuer.")

        return km

    def save(self, commit=True):
        instance = super().save(commit=False)

        voiture = self.exemplaire
        if voiture:
            instance.voiture_exemplaire = voiture

        # Colonne NOT NULL du modèle
        km = self.cleaned_data.get("kilometres_remplacement_embrayage")
        if km is not None:
            instance.kilometrage_embrayage = km

        # ==================================================
        # MAIN-D'ŒUVRE (toujours, indépendamment du kilométrage)
        # ==================================================
        heures = self.cleaned_data.get("temps_heures") or 0
        minutes = self.cleaned_data.get("temps_minutes") or 0
        taux_horaire = self.cleaned_data.get("taux_horaire")

        total_minutes = heures * 60 + minutes

        main = instance.main_oeuvre if instance.main_oeuvre_id else None

        if main:
            main.temps_minutes = total_minutes

            if taux_horaire is not None:
                main.taux_horaire = taux_horaire

            main.save(update_fields=["temps_minutes", "taux_horaire"])

        else:
            main = MainDoeuvre.objects.create(
                utilisateur=self.user,
                temps_minutes=total_minutes,
                taux_horaire=taux_horaire or 0,  # évite un NULL sur le taux
            )
            instance.main_oeuvre = main

        if commit:
            instance.save()

        return instance

    def clean_serrage_roues(self):
        serrage_roues = self.cleaned_data.get("serrage_roues")

        if serrage_roues != RouesSerrageEtat.FAIT:
            raise forms.ValidationError(
                _("Vous devez confirmer que le serrage des roues est FAIT avant de valider.")
            )

        return serrage_roues