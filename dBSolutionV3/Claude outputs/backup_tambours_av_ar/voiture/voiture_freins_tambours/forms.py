from django import forms
from django.utils.translation import gettext_lazy as _

from ..voiture_freins_av.forms import ModelesEquipesMixin
from .models import VoitureFreinsTambour

CHAMPS_DECIMAUX = ("diametre_tambour", "diametre_max_tambour", "largeur_tambour", "epaisseur_garnitures",
                   "epaisseur_min_garnitures", "entraxe", "alesage")
EXEMPLES = {
    "designation": "Tambours Ø 228 mm – 4 × 100", "marque_tambour": "Brembo", "numero_oem_tambour": "",
    "diametre_tambour": "228", "diametre_max_tambour": "229,5", "largeur_tambour": "42",
    "marque_machoires": "Bosch", "epaisseur_garnitures": "5", "epaisseur_min_garnitures": "1,5",
    "nombre_trous": "4", "entraxe": "100", "alesage": "57,1",
}


class VoitureFreinsTambourForm(ModelesEquipesMixin, forms.ModelForm):
    ORDRE_DEBUT = ["designation", "essieu", "fabricants", "constructeur", "voitures_modeles"]

    class Meta:
        model = VoitureFreinsTambour
        exclude = ["voitures_exemplaires", "societe"]
        widgets = {"remarques": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        data = kwargs.get("data") if "data" in kwargs else (args[0] if args else None)
        if data is not None:
            data = data.copy()
            for champ in CHAMPS_DECIMAUX:
                if data.get(champ):
                    data[champ] = data[champ].replace(",", ".")
            if "data" in kwargs:
                kwargs["data"] = data
            else:
                args = (data,) + tuple(args[1:])
        super().__init__(*args, **kwargs)
        self.configurer_modeles()
        for nom, champ in self.fields.items():
            if nom in ("voitures_modeles", "constructeur", "fabricants"):
                continue
            champ.widget.attrs.setdefault("class", "border rounded px-3 py-2 w-full text-sm")
            if EXEMPLES.get(nom):
                champ.widget.attrs.setdefault("placeholder", _("Ex : ") + EXEMPLES[nom])
