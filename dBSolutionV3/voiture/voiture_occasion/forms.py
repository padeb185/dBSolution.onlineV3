from django import forms
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

from .models import FraisOccasion, VehiculeOccasion

ROLES_VENDEUR = ("vendeur", "direction")


class VehiculeOccasionForm(forms.ModelForm):
    class Meta:
        model = VehiculeOccasion
        fields = ["statut", "origine", "date_entree", "vendeur", "prix_affiche", "regime_tva_prevu",
                  "garantie_duree", "garantie_unite", "garantie_provision", "remarques"]
        widgets = {
            "date_entree": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        Utilisateur = get_user_model()
        vendeurs = Utilisateur.objects.filter(societe=societe, is_active=True, role__in=ROLES_VENDEUR)
        if self.instance.vendeur_id:
            vendeurs = vendeurs | Utilisateur.objects.filter(pk=self.instance.vendeur_id)
        self.fields["vendeur"].queryset = vendeurs.distinct().order_by("prenom", "nom")
        self.fields["vendeur"].empty_label = _("— Aucun —")


class FraisOccasionForm(forms.ModelForm):
    class Meta:
        model = FraisOccasion
        fields = ["date", "type_frais", "libelle", "montant_htva"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}
