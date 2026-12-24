"""Formulaires des commandes de véhicules (espace Direction)."""
from django import forms
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from .commande_calcul import ecrire_options, lire_options
from .models import CommandeVehicule

CSS = "border rounded px-2 py-1 w-full"


def _styler(form):
    for nom, champ in form.fields.items():
        if not isinstance(champ.widget, (forms.CheckboxInput, forms.HiddenInput)):
            champ.widget.attrs.setdefault("class", CSS)


class CommandeVehiculeForm(forms.ModelForm):
    options_texte = forms.CharField(
        label=_("Options"), required=False,
        widget=forms.Textarea(attrs={"rows": 6, "placeholder": _("Toit ouvrant ; 1250\nPeinture métallisée ; 890")}),
        help_text=_("Une option par ligne : libellé ; prix TTC. Le prix est facultatif."))

    class Meta:
        model = CommandeVehicule
        fields = ["variante", "marque", "modele", "generation", "variante_libelle", "moteur", "puissance_ch", "energie",
                  "boite", "couleur", "code_couleur", "interieur", "prix_base", "remise", "frais", "fournisseur",
                  "vendeur", "remarques"]
        widgets = {"variante": forms.HiddenInput(), "remarques": forms.Textarea(attrs={"rows": 3}),
                   "couleur": forms.TextInput(attrs={"list": "liste-couleurs"})}

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        if societe is not None and "fournisseur" in self.fields:
            self.fields["fournisseur"].queryset = self.fields["fournisseur"].queryset.filter(societe=societe)
        if self.instance and self.instance.pk and not self.is_bound:
            self.fields["options_texte"].initial = ecrire_options(self.instance.options)
        _styler(self)

    def clean(self):
        donnees = super().clean()
        base, remise = donnees.get("prix_base"), donnees.get("remise") or 0
        if base is not None and remise and remise > base:
            self.add_error("remise", _("La remise dépasse le prix de base."))
        return donnees

    def save(self, commit=True):
        self.instance.options = lire_options(self.cleaned_data.get("options_texte"))
        return super().save(commit=commit)


class PasserCommandeForm(forms.ModelForm):
    """Concrétiser une simulation : la commande est passée."""

    class Meta:
        model = CommandeVehicule
        fields = ["date_commande", "numero_commande", "date_livraison_prevue", "acompte", "date_acompte"]
        widgets = {n: forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")
                   for n in ("date_commande", "date_livraison_prevue", "date_acompte")}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date_commande"].required = True
        if not self.is_bound and not self.instance.date_commande:
            self.fields["date_commande"].initial = timezone.localdate()
        _styler(self)

    def clean(self):
        donnees = super().clean()
        acompte = donnees.get("acompte") or 0
        if acompte and acompte > (self.instance.prix_total or 0):
            self.add_error("acompte", _("L'acompte dépasse le prix total."))
        commande, livraison = donnees.get("date_commande"), donnees.get("date_livraison_prevue")
        if commande and livraison and livraison < commande:
            self.add_error("date_livraison_prevue", _("La livraison prévue est antérieure à la commande."))
        return donnees


class LivraisonForm(forms.ModelForm):
    class Meta:
        model = CommandeVehicule
        fields = ["date_livraison"]
        widgets = {"date_livraison": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date_livraison"].required = True
        if not self.is_bound and not self.instance.date_livraison:
            self.fields["date_livraison"].initial = timezone.localdate()
        _styler(self)
