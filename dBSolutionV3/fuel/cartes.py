"""
Champ « carte carburant / recharge » commun aux formulaires carburant, recharge électrique et AdBlue.
"""
from django import forms
from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from .models import CarteCarburant

FAMILLE_TYPES = {
    "carburant": ("CARBURANT", "MIXTE"),
    "adblue": ("CARBURANT", "MIXTE"),
    "electricite": ("RECHARGE", "MIXTE"),
}


def configurer_champ_carte(form, famille):
    """Cartes actives compatibles (+ la carte déjà enregistrée), libellé, carte attribuée au véhicule par défaut."""
    if "carte" not in form.fields:
        return

    champ = form.fields["carte"]
    actuelle = getattr(form.instance, "carte_id", None)
    qs = CarteCarburant.objects.filter(type_carte__in=FAMILLE_TYPES[famille]).select_related("fournisseur")
    societe = getattr(form, "societe", None)
    if societe is not None:
        qs = qs.filter(societe=societe)
    qs = qs.filter(Q(actif=True) | Q(pk=actuelle)) if actuelle else qs.filter(actif=True)
    champ.queryset = qs.order_by("nom")
    champ.required = False
    champ.label = _("Carte carburant / recharge")
    champ.empty_label = _("Aucune (paiement direct)")
    champ.help_text = _("Carte à relevé hebdomadaire / mensuel : la dépense est payée au fournisseur à l'échéance du relevé.")
    champ.widget.attrs.setdefault("class", "border rounded px-3 py-2 w-full text-sm")

    # Nouvelle saisie : carte attribuée au véhicule (une seule) proposée par défaut
    if not form.is_bound and not actuelle and not form.initial.get("carte"):
        vehicule = form.initial.get("voiture_exemplaire")
        if vehicule:
            cartes = list(champ.queryset.filter(voiture_exemplaire=vehicule)[:2])
            if len(cartes) == 1:
                form.initial["carte"] = cartes[0].pk


def verifier_carte(form, famille):
    """Erreurs : carte incompatible avec l'énergie, ou attribuée à un autre véhicule."""
    carte = form.cleaned_data.get("carte")
    if not carte:
        return
    if not carte.accepte(famille):
        form.add_error("carte", _("Cette carte n'accepte pas ce type de dépense (%(type)s).")
                       % {"type": carte.get_type_carte_display()})
    vehicule = form.cleaned_data.get("voiture_exemplaire")
    if carte.voiture_exemplaire_id and vehicule and carte.voiture_exemplaire_id != getattr(vehicule, "pk", vehicule):
        form.add_error("carte", _("Cette carte est attribuée au véhicule %(immat)s.")
                       % {"immat": carte.voiture_exemplaire.immatriculation})


class CarteCarburantForm(forms.ModelForm):
    numero_complet = forms.CharField(
        label=_("Numéro complet (contrôle)"), required=False, max_length=30,
        widget=forms.TextInput(attrs={"inputmode": "numeric", "autocomplete": "off", "placeholder": "7002 1234 5678 9012"}),
        help_text=_("Facultatif : réseau, longueur et clé de Luhn contrôlés, puis seuls les 4 derniers chiffres "
                    "et le réseau sont enregistrés. Le numéro complet n'est jamais conservé."))
    field_order = ["nom", "fournisseur", "type_carte", "numero_complet", "numero_fin"]

    class Meta:
        model = CarteCarburant
        fields = ["nom", "fournisseur", "type_carte", "numero_fin", "voiture_exemplaire", "titulaire",
                  "date_expiration", "plafond_journalier", "plafond_mensuel",
                  "mode_paiement", "delai_paiement_jours", "compte_tresorerie", "actif", "remarques"]
        widgets = {
            "date_expiration": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "numero_fin": forms.TextInput(attrs={"inputmode": "numeric", "pattern": "[0-9]{4}", "maxlength": "4",
                                                 "placeholder": "1234", "autocomplete": "off"}),
            "remarques": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.societe = societe
        from compta.models import CompteTresorerie
        from fournisseur.models import Fournisseur
        from utilisateurs.models import Utilisateur
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        if societe is not None:
            self.fields["fournisseur"].queryset = Fournisseur.objects.filter(
                Q(societe=societe) | Q(societe__isnull=True)).order_by("nom")
            self.fields["voiture_exemplaire"].queryset = VoitureExemplaire.objects.filter(
                societe=societe).select_related("voiture_marque", "voiture_modele").order_by("immatriculation")
            self.fields["titulaire"].queryset = Utilisateur.objects.filter(
                societe=societe, is_active=True).order_by("nom", "prenom")
            self.fields["compte_tresorerie"].queryset = CompteTresorerie.objects.filter(
                societe=societe, actif=True).exclude(type="CAISSE").order_by("nom")
        self.fields["voiture_exemplaire"].empty_label = _("Tous les véhicules")
        self.fields["compte_tresorerie"].empty_label = _("Compte bancaire principal (550000)")
        for nom, champ in self.fields.items():
            if not isinstance(champ.widget, forms.CheckboxInput):
                champ.widget.attrs.setdefault("class", "border rounded px-3 py-2 w-full")

    def clean_numero_fin(self):
        n = (self.cleaned_data.get("numero_fin") or "").strip().replace(" ", "")
        if n and (not n.isdigit() or len(n) != 4):
            raise forms.ValidationError(_("Indiquez exactement les 4 derniers chiffres."))
        return n

    def clean_numero_complet(self):
        from core.paiement import analyser_carte
        brut = (self.cleaned_data.get("numero_complet") or "").strip()
        if not brut:
            return ""
        r = analyser_carte(brut)
        if r["erreur"]:
            raise forms.ValidationError(r["erreur"])
        self.instance.reseau = r["reseau"]
        return r["fin"]          # le numéro complet ne quitte pas le formulaire

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("numero_complet"):
            cleaned["numero_fin"] = cleaned["numero_complet"]
            self.instance.numero_fin = cleaned["numero_complet"]
        if cleaned.get("mode_paiement") == "INSTANTANE":
            cleaned["delai_paiement_jours"] = 0
        return cleaned


def initial_carte(request, vehicules, initial):
    """
    Saisie lancée depuis « Utiliser une carte » (?carte=<id>&exemplaire=<uuid>) : carte et véhicule pré-remplis.
    La carte doit appartenir à la société ; le véhicule attribué à la carte est prioritaire.
    """
    carte_id = request.GET.get("carte")
    if not carte_id or not str(carte_id).isdigit():
        return completer_vehicule(vehicules, initial)
    carte = CarteCarburant.objects.filter(pk=carte_id, societe=request.user.societe, actif=True).first()
    if carte is None:
        return completer_vehicule(vehicules, initial)
    initial = dict(initial, carte=carte.pk)
    vehicule = None
    if carte.voiture_exemplaire_id:
        vehicule = vehicules.filter(pk=carte.voiture_exemplaire_id).first()
    elif request.GET.get("exemplaire") and not initial.get("voiture_exemplaire"):
        try:
            vehicule = vehicules.filter(pk=request.GET["exemplaire"]).first()
        except (ValueError, Exception):
            vehicule = None
    if vehicule is not None:
        initial.update(voiture_exemplaire=vehicule.pk, immatriculation=vehicule.immatriculation)
    return completer_vehicule(vehicules, initial)


def completer_vehicule(vehicules, initial):
    """
    Véhicule déjà choisi (carte, page du véhicule) : marque, modèle, réservoir / batterie et kilométrage actuel
    pré-remplis comme après un choix dans la liste (les formulaires ne les remplissent sinon qu'en modification).
    Les noms des champs couvrent les trois formulaires (carburant, recharge, AdBlue) ; les autres sont ignorés.
    """
    pk = initial.get("voiture_exemplaire")
    if not pk:
        return initial
    try:
        v = vehicules.select_related("voiture_modele", "voiture_modele__voiture_marque").filter(pk=pk).first()
    except Exception:
        v = None
    if v is None:
        return initial
    modele = getattr(v, "voiture_modele", None)
    marque = getattr(modele, "voiture_marque", None) if modele else None
    km = v.kilometres_chassis or 0
    valeurs = {
        "immatriculation": v.immatriculation or "",
        "voiture_marque": getattr(marque, "nom_marque", "") or "",
        "voiture_modele": getattr(modele, "nom_modele", "") or "",
        "taille_reservoir_display": getattr(modele, "taille_reservoir", None) or 0,
        "capacite_batterie_display": getattr(modele, "capacite_batterie", None) or 0,
        "kilometres_chassis": km,   # kilométrage avant le plein ; le nouveau reste à saisir
    }
    return {**valeurs, **{k: val for k, val in initial.items() if val not in (None, "")}}
