from datetime import date

from django.core.exceptions import ValidationError

from django import forms
from decimal import Decimal, ROUND_HALF_UP
from .models import Electricite
from django.utils.translation import gettext_lazy as _


class ElectriciteForm(forms.ModelForm):
    voiture_marque = forms.CharField(label="Marque", required=False, disabled=True)
    voiture_modele = forms.CharField(label="Modèle", required=False, disabled=True)

    capacite_batterie_display = forms.DecimalField(
        label=_("Capacité batterie max (kWh)"),
        required=False,
        disabled=True,
        max_digits=10,
        decimal_places=2,
    )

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



    TVA_PAYS = {
        'AT': Decimal('20.0'),
        'BE': Decimal('21.0'),
        'BG': Decimal('20.0'),
        'HR': Decimal('25.0'),
        'CY': Decimal('19.0'),
        'CZ': Decimal('21.0'),
        'DK': Decimal('25.0'),
        'EE': Decimal('24.0'),
        'FI': Decimal('25.5'),
        'FR': Decimal('20.0'),
        'DE': Decimal('19.0'),
        'GR': Decimal('24.0'),
        'HU': Decimal('27.0'),
        'IE': Decimal('23.0'),
        'IT': Decimal('22.0'),
        'LV': Decimal('21.0'),
        'LT': Decimal('21.0'),
        'LU': Decimal('17.0'),
        'MT': Decimal('18.0'),
        'NL': Decimal('21.0'),
        'PL': Decimal('23.0'),
        'PT': Decimal('23.0'),
        'RO': Decimal('21.0'),
        'SK': Decimal('23.0'),
        'SI': Decimal('22.0'),
        'ES': Decimal('21.0'),
        'SE': Decimal('25.0'),
        'GB': Decimal('20.0'),
    }

    class Meta:
        model = Electricite

        fields = [
            "voiture_exemplaire",
            "immatriculation",

            "kilometres_chassis",
            "kilometrage_electricite",

            "date_recharge",
            "type_carburant",
            "kW",
            "niveau_restant",
            "recharge_complete",
            "prix_recharge",
            "nom_station",
            "pays",
            "carte",
        ]

        widgets = {
            "voiture_exemplaire": forms.HiddenInput(),

            # Niveau avant la recharge : fin de réserve, réserve, ¼, ½, ¾ (comme l'application CarsCosts)
            "niveau_restant": forms.RadioSelect(attrs={"class": "choix-niveau"}),

            "date_recharge": forms.DateInput(
                attrs={
                    "type": "date",
                },
                format="%Y-%m-%d",
            ),

            "immatriculation": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": _(
                        "Commencez à saisir une immatriculation"
                    ),
                    "autocomplete": "off",
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        self.societe = kwargs.pop("societe", None)

        super().__init__(*args, **kwargs)
        # Pays par défaut : pays du tenant (Societe.pays)
        if ("pays" in self.fields and not self.is_bound and not getattr(self.instance, "pk", None)
                and not self.initial.get("pays")):
            from core.pays import pays_societe
            self.initial["pays"] = pays_societe()

        # Niveau restant : boutons sans choix vide (aucun bouton coché = non renseigné)
        if "niveau_restant" in self.fields:
            from recharge.models import NiveauReservoir
            self.fields["niveau_restant"].choices = NiveauReservoir.choices
            self.fields["niveau_restant"].required = False

        self.order_fields([
            "voiture_exemplaire",
            "immatriculation",

            "voiture_marque",
            "voiture_modele",
            "capacite_batterie_display",

            "kilometres_chassis",
            "kilometrage_electricite",
            "kilometrage_variation",

            "date_recharge",
            "type_carburant",

            "kW",
            "niveau_restant",
            "recharge_complete",
            "prix_recharge",
            "nom_station",

            "pays",
            "carte",
        ])

        # Réseau de recharge / borne (Tesla, Ionity, Fastned…) : liste + logo
        if "nom_station" in self.fields:
            from fuel.stations import CHOIX_BORNES_RECHARGE, choix_avec_valeur
            self.fields["nom_station"] = forms.ChoiceField(
                label=_("Borne / réseau de recharge"),
                required=False,
                choices=choix_avec_valeur(CHOIX_BORNES_RECHARGE, getattr(self.instance, "nom_station", "")),
                widget=forms.Select(attrs={"class": "input choix-station", "data-dossier-logo": "recharge"}),
            )

        # Carte carburant / recharge (cartes actives compatibles, carte du véhicule par défaut)
        from fuel.cartes import configurer_champ_carte
        configurer_champ_carte(self, "electricite")


        # =========================
        # VARIATION KILOMÉTRAGE
        # =========================
        if "kilometrage_variation" in self.fields:

            variation = 0

            if (
                    self.instance
                    and self.instance.pk
                    and self.instance.kilometrage_electricite is not None
            ):
                # À adapter suivant l'endroit où tu stockes
                # le kilométrage précédent
                variation = self.instance.kilometrage_variation or 0

            self.fields["kilometrage_variation"].initial = variation


        voiture = None

        voiture_id = self.data.get("voiture_exemplaire") or self.initial.get("voiture_exemplaire")

        if voiture_id:
            from voiture.voiture_exemplaire.models import VoitureExemplaire

            voiture = VoitureExemplaire.objects.select_related(
                "voiture_modele",
                "voiture_modele__voiture_marque"
            ).filter(id=voiture_id).first()

        if not voiture and self.instance and getattr(self.instance, "pk", None):
            try:
                voiture = self.instance.voiture_exemplaire
            except Exception:
                voiture = None

        if voiture:
            self.fields["voiture_marque"].initial = voiture.voiture_modele.voiture_marque.nom_marque
            self.fields["voiture_modele"].initial = voiture.voiture_modele.nom_modele
            self.fields["capacite_batterie_display"].initial = (
                voiture.voiture_modele.capacite_batterie or 0
            )

            if not self.data.get("kilometrage_electricite"):
                self.fields["kilometrage_electricite"].initial = voiture.kilometres_chassis

            self.fields["voiture_exemplaire"].initial = voiture.id

        if self.instance and self.instance.pk:
            # Modification : reprendre la date enregistrée
            if self.instance.date_recharge:
                self.fields["date_recharge"].initial = self.instance.date_recharge
        else:
            # Création : date du jour
            self.fields["date_recharge"].initial = date.today()



    def clean_kilometrage_electricite(self):
        kilometrage_electricite = self.cleaned_data.get("kilometrage_electricite")

        voiture = (
            self.cleaned_data.get("voiture_exemplaire")
            or getattr(self.instance, "voiture_exemplaire", None)
        )

        if kilometrage_electricite is None:
            return kilometrage_electricite

        if kilometrage_electricite < 0:
            raise ValidationError(
                "Le kilométrage ne peut pas être négatif."
            )

        if voiture:
            kilometrage_actuel = voiture.kilometres_chassis or 0

            if kilometrage_electricite < kilometrage_actuel:
                raise ValidationError(
                    "Le kilométrage ne peut pas être inférieur "
                    f"au kilométrage actuel du véhicule "
                    f"({kilometrage_actuel} km)."
                )

        return kilometrage_electricite



    def clean(self):
        cleaned_data = super().clean()

        voiture = cleaned_data.get("voiture_exemplaire")
        kw = cleaned_data.get("kW")

        if voiture:
            modele = getattr(voiture, "voiture_modele", None)

            capacite_max = (
                getattr(modele, "capacite_batterie", None)
                if modele
                else None
            )

            if (
                kw is not None
                and capacite_max
                and kw > capacite_max
            ):
                self.add_error(
                    "kW",
                    (
                        f"La quantité saisie ({kw} kWh) dépasse "
                        f"la capacité maximale de la batterie "
                        f"({capacite_max} kWh)."
                    ),
                )

        from fuel.cartes import verifier_carte
        verifier_carte(self, "electricite")

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)

        voiture = getattr(instance, "voiture_exemplaire", None)

        instance.kilometrage_electricite = self.cleaned_data.get("kilometrage_electricite", 0)

        if voiture and instance.kilometrage_electricite >= voiture.kilometres_chassis:
            voiture.kilometres_chassis = instance.kilometrage_electricite
            voiture.save()

        if voiture:
            instance.voiture_marque = voiture.voiture_marque
            instance.voiture_modele = voiture.voiture_modele

        if instance.kW and instance.kW > 0 and instance.prix_recharge:
            instance.prix_watt = (
                Decimal(instance.prix_recharge) / Decimal(instance.kW)
            ).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)

            taux_tva = self.TVA_PAYS.get(instance.pays, Decimal('0.0'))

            instance.montant_tva = (
                Decimal(instance.prix_recharge) * taux_tva / Decimal('100.0')
            ).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

            instance.montant_ht = (
                Decimal(instance.prix_recharge) - instance.montant_tva
            ).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        else:
            instance.prix_watt = Decimal('0.0')
            instance.montant_tva = Decimal('0.0')
            instance.montant_ht = Decimal('0.0')

        if commit:
            instance.save()

        return instance