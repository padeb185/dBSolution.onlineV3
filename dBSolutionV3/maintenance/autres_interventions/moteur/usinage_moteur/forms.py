from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from maindoeuvre.models import MainDoeuvre
from maintenance.obligatoires import ChampsObligatoiresMaintenanceMixin

from .models import OPERATIONS, OPERATIONS_AUTRES, OperationUsinage, UsinageMoteur, ZoneUsinage

_C = "border rounded px-2 py-1 bg-white"

# (zone, préfixe du formset) dans l'ordre d'affichage
ZONES = [(ZoneUsinage.CULASSE, "cu"), (ZoneUsinage.BAS_MOTEUR, "bm"), (ZoneUsinage.PISTON, "pi")]


class UsinageMoteurForm(ChampsObligatoiresMaintenanceMixin, forms.ModelForm):
    temps_heures = forms.IntegerField(required=False, min_value=0)
    temps_minutes = forms.IntegerField(required=False, min_value=0, max_value=59)

    kilometrage_variation = forms.IntegerField(
        required=False,
        label=_("Variation du kilométrage"),
        widget=forms.NumberInput(attrs={"readonly": "readonly", "class": "input"}),
    )

    class Meta:
        model = UsinageMoteur
        exclude = {
            "moteur_lie",
            "maintenance",
            "voiture_exemplaire",
            "main_oeuvre",
            "kilometres_boite_rollback",
            "kilometres_moteur_rollback",
            "kilometres_embrayage_rollback",
            "kilometres_boite",
            "kilometres_moteur",
            "kilometres_embrayage",
        }
        _mm = {"step": "0.001", "min": "0"}
        widgets = {
            "remarques": forms.Textarea(attrs={"rows": 4, "placeholder": _("Ajoutez des remarques ici...")}),
            "date_depot": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "date_retour": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "kilometres_chassis": forms.NumberInput(attrs={"readonly": "readonly", "class": "bg-gray-100 cursor-not-allowed"}),
            "nombre_cylindres": forms.NumberInput(attrs={"min": "1", "max": "16"}),
            "alesage_origine_mm": forms.NumberInput(attrs=_mm),
            "alesage_final_mm": forms.NumberInput(attrs=_mm),
            "course_mm": forms.NumberInput(attrs=_mm),
            "planage_culasse_mm": forms.NumberInput(attrs=_mm),
            "planage_bloc_mm": forms.NumberInput(attrs=_mm),
            "epaisseur_joint_culasse_mm": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        self.exemplaire = kwargs.pop("exemplaire", None)
        super().__init__(*args, **kwargs)

        variation = 0
        if (self.instance and self.instance.pk and self.instance.kilometrage_usinage is not None
                and self.exemplaire and self.exemplaire.kilometres_chassis is not None):
            variation = self.instance.kilometrage_usinage - self.exemplaire.kilometres_chassis
        self.fields["kilometrage_variation"].initial = variation

        # Casse moteur liée : uniquement celles du véhicule
        if "casse_liee" in self.fields:
            from maintenance.autres_interventions.moteur.casse_moteur.models import CasseMoteur
            qs = CasseMoteur.objects.none()
            if self.exemplaire:
                qs = CasseMoteur.objects.filter(voiture_exemplaire=self.exemplaire).order_by("-id")
            self.fields["casse_liee"].queryset = qs
            self.fields["casse_liee"].label_from_instance = lambda c: (
                f"{c.date:%d/%m/%Y} – {c.kilometrage_casse} km – {c.cause_affichee}")

        if self.instance and self.instance.main_oeuvre_id:
            mo = self.instance.main_oeuvre
            self.fields["temps_heures"].initial = mo.heures
            self.fields["temps_minutes"].initial = mo.minutes
            self.fields["taux_horaire"].initial = mo.taux_horaire

        if self.user:
            if "tech_technicien" in self.fields:
                self.fields["tech_technicien"].initial = self.user
                self.fields["tech_technicien"].disabled = True
            if "tech_societe" in self.fields:
                self.fields["tech_societe"].initial = self.user.societe
                self.fields["tech_societe"].disabled = True

    def clean(self):
        cleaned = super().clean()
        if (cleaned.get("temps_minutes") or 0) >= 60:
            raise ValidationError(_("Les minutes ne peuvent pas dépasser 59."))

        depot, retour = cleaned.get("date_depot"), cleaned.get("date_retour")
        if depot and retour and retour < depot:
            self.add_error("date_retour", _("La date de retour précède la date de dépôt."))

        km = cleaned.get("kilometrage_usinage")
        voiture = self.exemplaire or (self.instance.voiture_exemplaire if self.instance else None)
        if voiture and km not in (None, ""):
            km_ref = (self.instance.kilometres_chassis if self.instance and self.instance.pk
                      else voiture.kilometres_chassis) or 0
            if self.instance and self.instance.pk:
                km_ref = min(km_ref, self.instance.kilometrage_usinage or km_ref)
            if Decimal(str(km)) < Decimal(str(km_ref)):
                self.add_error("kilometrage_usinage", _("Le kilométrage doit être ≥ %(km)s") % {"km": km_ref})
        return cleaned

    def enregistrer_main_oeuvre(self, instance):
        heures = self.cleaned_data.get("temps_heures") or 0
        minutes = self.cleaned_data.get("temps_minutes") or 0
        taux = self.cleaned_data.get("taux_horaire") or 0
        total = heures * 60 + minutes
        if instance.main_oeuvre_id:
            mo = instance.main_oeuvre
            mo.temps_minutes = total
            mo.taux_horaire = taux
            mo.save(update_fields=["temps_minutes", "taux_horaire"])
        else:
            instance.main_oeuvre = MainDoeuvre.objects.create(
                utilisateur=self.user, temps_minutes=total, taux_horaire=taux,
            )


class OperationUsinageForm(forms.ModelForm):
    ZONE = None   # renseignée par la sous-classe de chaque zone

    class Meta:
        model = OperationUsinage
        fields = ("operation", "precision", "cylindre", "cote_mm", "statut", "fabricant", "quantite", "prix")
        widgets = {
            "operation": forms.Select(attrs={"class": _C + " w-72"}),
            "precision": forms.TextInput(attrs={"class": _C + " w-40", "placeholder": _("Précision")}),
            "cylindre": forms.NumberInput(attrs={"class": _C + " w-16 text-center", "min": "1", "max": "16"}),
            "cote_mm": forms.NumberInput(attrs={"class": _C + " w-24 text-right", "step": "0.001"}),
            "statut": forms.Select(attrs={"class": _C}),
            "fabricant": forms.Select(attrs={"class": _C + " w-40"}),
            "quantite": forms.NumberInput(attrs={"class": _C + " w-16 text-right", "min": "0"}),
            "prix": forms.NumberInput(attrs={"class": _C + " w-24 text-right", "step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        ops = OPERATIONS.get(self.ZONE) if self.ZONE else [op for z in OPERATIONS.values() for op in z]
        self.fields["operation"].choices = [("", _("— Choisir —"))] + list(ops)

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("operation") in OPERATIONS_AUTRES and not cleaned.get("precision"):
            self.add_error("precision", _("Précisez l'opération."))
        return cleaned

    def has_changed(self):
        # une ligne ajoutée sans opération choisie n'est pas enregistrée
        if self.is_bound and not self.instance.pk:
            return bool(self.data.get(self.add_prefix("operation")))
        return super().has_changed()


def _formset_zone(zone):
    form = type(f"OperationUsinageForm_{zone}", (OperationUsinageForm,), {"ZONE": zone})
    return forms.inlineformset_factory(UsinageMoteur, OperationUsinage, form=form, extra=0, can_delete=True)


FORMSETS_ZONES = {zone: _formset_zone(zone) for zone, _p in ZONES}


def formsets_operations(instance, data=None):
    """[(zone, libellé, formset)] — un formset par zone (culasse, bas moteur, pistons)."""
    res = []
    for zone, prefix in ZONES:
        qs = OperationUsinage.objects.filter(zone=zone)
        fs = FORMSETS_ZONES[zone](data, instance=instance, prefix=prefix, queryset=qs)
        res.append((zone, zone.label, fs))
    return res
