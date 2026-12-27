from django import forms
from django.utils.translation import gettext_lazy as _

from .models import ToleranceMoteur
from .tolerances import CHAMPS, GROUPES, CHAMPS_TOLERANCES, CHAMPS_CHAMBRE, normaliser_code, normaliser_motoriste

_COTE = {"step": "0.01", "min": "0", "inputmode": "decimal", "class": "input cote"}


class ToleranceMoteurForm(forms.ModelForm):
    class Meta:
        model = ToleranceMoteur
        fields = ["motoriste", "code_moteur", "preparation", "source", *CHAMPS, "remarques"]
        widgets = {"remarques": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nom in CHAMPS:
            self.fields[nom].widget.attrs.update(_COTE)
        for nom in ("motoriste", "code_moteur", "preparation", "source"):
            self.fields[nom].widget.attrs.update({"class": "input"})

    def clean(self):
        cleaned = super().clean()
        motoriste, code = cleaned.get("motoriste"), cleaned.get("code_moteur") or ""
        preparation = cleaned.get("preparation") or "standard"
        if motoriste:
            doublons = [t for t in ToleranceMoteur.objects.filter(motoriste__iexact=" ".join(motoriste.split()),
                                                                   preparation=preparation)
                        .exclude(pk=self.instance.pk)
                        if normaliser_motoriste(t.motoriste) == normaliser_motoriste(motoriste)
                        and normaliser_code(t.code_moteur) == normaliser_code(code)]
            if doublons:
                raise forms.ValidationError(_("Des tolérances existent déjà pour ce constructeur, ce code moteur et "
                                              "cette préparation."))
        if not any(cleaned.get(c) is not None for c in CHAMPS):
            raise forms.ValidationError(_("Renseignez au moins une tolérance."))
        for nom, _lib, _g in CHAMPS_TOLERANCES:
            if nom.endswith("_min"):
                maxi = nom[:-4] + "_max"
                if cleaned.get(nom) is not None and cleaned.get(maxi) is not None and cleaned[nom] > cleaned[maxi]:
                    self.add_error(maxi, _("Le maxi doit être supérieur ou égal au mini."))
        return cleaned

    def groupes(self):
        """[(titre, [champs])] pour le gabarit."""
        par_groupe = {}
        for nom, _lib, groupe in CHAMPS_TOLERANCES + CHAMPS_CHAMBRE:
            par_groupe.setdefault(groupe, []).append(self[nom])
        return [(titre, par_groupe.get(cle, [])) for cle, titre in GROUPES]
