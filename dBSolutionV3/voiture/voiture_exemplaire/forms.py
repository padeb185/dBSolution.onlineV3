from django import forms
from django.utils.translation import gettext_lazy as _
from .models import VoitureExemplaire
from .utils_vin import VinDecoderService
from .immatriculation import exemples_par_pays, regles_par_pays, valider_immatriculation
import json

INVALID_VIN_CHARS = set("IOQ")


def valider_kilometrage_achat(form, cleaned_data):
    """
    Neuf : kilométrage de départ = 0.
    Occasion : kilométrage de départ obligatoire, ≤ kilométrage châssis.
    """
    etat = cleaned_data.get("etat_achat")
    km = cleaned_data.get("kilometrage_achat")
    km_chassis = cleaned_data.get("kilometres_chassis", form.instance.kilometres_chassis)
    if etat == "NEUF":
        cleaned_data["kilometrage_achat"] = 0
    elif etat == "OCCASION" and km in (None, ""):
        form.add_error("kilometrage_achat", _("Indiquez le kilométrage de départ du véhicule d'occasion."))
    elif etat == "OCCASION" and km is not None and km_chassis is not None and km > km_chassis:
        form.add_error(
            "kilometrage_achat",
            _("Le kilométrage de départ ne peut pas dépasser le kilométrage actuel (%(km)s km).") % {"km": km_chassis},
        )
    return cleaned_data


class SelectModeleParMarque(forms.Select):
    """Liste des modèles : chaque option porte data-marque (filtrage par la marque choisie, voir base.html)."""

    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex, attrs)
        instance = getattr(value, "instance", None)
        if instance is not None:
            option["attrs"]["data-marque"] = str(instance.voiture_marque_id)
        return option


class VoitureExemplaireForm(forms.ModelForm):
    date_mise_en_circulation = forms.DateField(
        required=False,
        input_formats=["%Y-%m-%d", "%d/%m/%Y"],
        widget=forms.DateInput(
            format="%Y-%m-%d",
            attrs={
                "type": "date",
                "class": "input",
            }
        ),
        label=_("Date de mise en circulation")
    )

    # Plaque personnalisée (tous pays) : combinaison choisie, hors des formats officiels du pays
    plaque_personnalisee = forms.BooleanField(
        required=False,
        label=_("Plaque personnalisée"),
        help_text=_("Combinaison choisie par le propriétaire. Belgique : 8 caractères maximum, tirets compris, "
                    "au moins une lettre (1-PIERRE)."),
    )

    class Meta:
        model = VoitureExemplaire
        fields = (
            "voiture_marque",
            "voiture_modele",
            "pays",
            "immatriculation",
            "plaque_personnalisee",
            "etat_us",
            "comte_us",
            "region_plaque",
            "numero_vin",
            "type_utilisation",
            "cote_conduite",
            "kilometres_chassis",
            "etat_achat",
            "date_achat",
            "kilometrage_achat",
            "kilometres_moteur",
            "kilometres_boite",
            "kilometres_embrayage",
            "kilometres_dernier_entretien",
            "kilometres_rodage",
            "kilometres_entretien",
            "mois_production",
            "date_mise_en_circulation",
            "teinte",
            "couleur",
            "code_couleur",
            
        )

        widgets = {
            "numero_vin": forms.TextInput(attrs={
                "maxlength": 17,
                "style": "text-transform:uppercase",
                "class": "input"
            }),
            "type_utilisation": forms.Select(attrs={"class": "input"}),
            "date_mise_en_circulation": forms.DateInput(attrs={
                "type": "date",
                "class": "input"
            }, format="%Y-%m-%d"),
            "est_apres_2010": forms.CheckboxInput(attrs={"class": "mt-2"}),
            "kilometrage_achat": forms.NumberInput(attrs={"min": "0"}),
            "date_achat": forms.DateInput(attrs={"type": "date", "class": "input"}, format="%Y-%m-%d"),
        }
        labels = {
            "etat_achat": _("Véhicule acheté"),
            "date_achat": _("Date d'achat"),
            "kilometrage_achat": _("Kilométrage de départ (km)"),
        }
        help_texts = {
            "type_utilisation": _("Location : véhicule loué (TVA déductible 100 %). Société / utilitaire / interne : "
                                  "véhicule de la société (TVA selon le pays). Privé / client : aucune écriture comptable. "
                                  "Revente : véhicule d'occasion à revendre, suivi dans le module occasion. "
                                  "Le financement et l'immobilisation liée sont recalculés à l'enregistrement."),
            "kilometrage_achat": _("Neuf : 0 km. Occasion : kilométrage du véhicule au moment de l'achat."),
            "code_couleur": _("Sur l'étiquette constructeur (montant de porte, compartiment moteur ou carnet d'entretien)."),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        # cascade : marque → modèle → génération → variante choisis dans la page (voiture_modele en champ caché)
        self.cascade = kwargs.pop("cascade", False)
        # Ajout depuis la fiche d'un modèle : modèle imposé (boîtes proposées d'après ce modèle)
        self.modele_impose = kwargs.pop("modele", None)
        super().__init__(*args, **kwargs)
        self.boite_choisie = None
        self.moteur_choisi = None
        self.embrayage_choisi = None

        self.fields["date_mise_en_circulation"].widget.format = "%Y-%m-%d"
        self.fields["date_achat"].required = False

        # Modèle filtré par la marque choisie (options marquées data-marque, filtrage côté navigateur)
        if "voiture_modele" in self.fields:
            champ = self.fields["voiture_modele"]
            champ.queryset = champ.queryset.select_related("voiture_marque").order_by(
                "voiture_marque__nom_marque", "nom_modele", "nom_variante")
            ancien = champ.widget
            champ.widget = SelectModeleParMarque(attrs=ancien.attrs, choices=ancien.choices)
            # Ordre : marque, modèle, génération (chronologique), phase, variante, puissance
            from django.forms.models import ModelChoiceIteratorValue
            from ..voiture_modele.tri import trier_modeles
            vide = [("", champ.empty_label)] if champ.empty_label is not None else []
            champ.widget.choices = vide + [(ModelChoiceIteratorValue(champ.prepare_value(m), m), champ.label_from_instance(m))
                                           for m in trier_modeles(champ.queryset)]
            champ.widget.is_required = champ.required

        if self.cascade:
            from ..voiture_marque.models import VoitureMarque
            self.fields["voiture_marque"].queryset = (VoitureMarque.objects.filter(modeles__isnull=False)
                                                      .distinct().order_by("nom_marque"))
            self.fields["voiture_marque"].required = True
            self.fields["voiture_modele"].required = True
            self.fields["voiture_modele"].widget = forms.HiddenInput()
            self.fields["voiture_modele"].error_messages["required"] = _(
                "Choisissez le modèle, la génération et la variante du véhicule.")

        # Boîte de vitesses (création uniquement) : choix entre manuelle et automatique quand le modèle
        # propose les deux ; une seule boîte compatible (ex. seulement automatique) → liée d'office.
        if self.instance._state.adding:      # (pk UUID déjà renseigné avant l'enregistrement)
            self._ajouter_champ_boite()
            # Moteur (avant la boîte) et embrayage (après) : boîtes possibles avec ce moteur,
            # embrayages possibles avec cette boîte et ce moteur
            self._ajouter_champs_moteur_embrayage()

        # Plaques USA : État puis comté (liste filtrée par l'État, rechargée côté navigateur)
        if "comte_us" in self.fields:
            from .plaques_usa import comtes, comtes_par_etat
            etat = (self.data.get(self.add_prefix("etat_us")) if self.is_bound
                    else self.initial.get("etat_us", getattr(self.instance, "etat_us", ""))) or ""
            choix = [("", "—")] + [(c, c) for c in comtes(etat)]
            actuel = getattr(self.instance, "comte_us", "")
            if actuel and (actuel, actuel) not in choix:
                choix.append((actuel, actuel))
            self.fields["comte_us"].widget = forms.Select(choices=choix, attrs={
                "data-comtes": json.dumps(comtes_par_etat(), ensure_ascii=False),
            })
            self.fields["comte_us"].help_text = _(
                "Nom imprimé (Géorgie, Iowa, Kentucky, Mississippi, Ohio, Tennessee), code dans un coin (Indiana, "
                "Kansas) ou code en tête du numéro (Alabama, Hawaï, Idaho, Montana, Nebraska, Dakota du Sud, "
                "Wyoming) : déduit du numéro s'il est laissé vide.")

        # Plaques Canada (province / territoire) et Mexique (État) : liste rechargée selon le pays
        if "region_plaque" in self.fields:
            from .plaques_regions import regions, regions_par_pays
            pays = (self.data.get(self.add_prefix("pays")) if self.is_bound
                    else self.initial.get("pays", getattr(self.instance, "pays", ""))) or ""
            self.fields["region_plaque"].widget = forms.Select(
                choices=[("", "—")] + regions(pays),
                attrs={"data-regions": json.dumps(regions_par_pays(), ensure_ascii=False)},
            )

        # Aide à la saisie : formats de plaque acceptés par pays (lu par le JS du template)
        if "immatriculation" in self.fields:
            # Fiche existante dont la plaque ne suit aucun format du pays : case « personnalisée » cochée
            if self.instance.pk and self.instance.immatriculation and not self.is_bound:
                try:
                    valider_immatriculation(self.instance.immatriculation, self.instance.pays)
                except forms.ValidationError:
                    self.fields["plaque_personnalisee"].initial = True
            self.fields["immatriculation"].widget.attrs.update({
                "data-regles": json.dumps(regles_par_pays(), ensure_ascii=False),
                "data-formats": json.dumps(exemples_par_pays(), ensure_ascii=False),
                "style": "text-transform:uppercase",
                "autocomplete": "off",
            })

    # ------------------------------------------------------------------
    # Boîte de vitesses
    # ------------------------------------------------------------------
    def _modele_pour_boites(self):
        """Modèle dont on propose les boîtes : imposé, soumis (formulaire renvoyé) ou initial."""
        if self.modele_impose is not None:
            return self.modele_impose
        if self.is_bound:
            return self.data.get(self.add_prefix("voiture_modele")) or None
        modele = self.initial.get("voiture_modele")
        return getattr(modele, "pk", modele) or None

    def _ajouter_champ_boite(self):
        from ..voiture_boite.choix import boites_compatibles, choix_boites, est_manuelle
        boites = boites_compatibles(self._modele_pour_boites())
        mixte = any(est_manuelle(b) for b in boites) and not all(est_manuelle(b) for b in boites)
        champ = forms.ChoiceField(
            label=_("Boîte de vitesses"),
            required=False,
            choices=[("", _("— Choisir —"))] + choix_boites(boites),
            help_text=(_("Le modèle existe en boîte manuelle et automatique : choisissez celle du véhicule.")
                       if mixte or self.cascade else
                       _("Plusieurs boîtes sont possibles pour ce modèle : choisissez celle du véhicule."))
                      + " " + _("La boîte et l'embrayage correspondant sont liés au véhicule."),
        )
        if not self.cascade and len(boites) <= 1:
            # Une seule boîte (ex. seulement automatique) ou aucune : rien à choisir, liaison d'office
            champ.widget = forms.HiddenInput()
            champ.help_text = ""
        # le champ suit directement le modèle dans le formulaire
        champs = list(self.fields.items())
        position = next((i + 1 for i, (nom, _f) in enumerate(champs) if nom == "voiture_modele"), 0)
        champs.insert(position, ("boite_vitesse", champ))
        self.fields = type(self.fields)(champs)

    def _modele_objet(self):
        from ..voiture_modele.models import VoitureModele
        modele = self._modele_pour_boites()
        if modele is None or isinstance(modele, VoitureModele):
            return modele
        try:
            return VoitureModele.objects.filter(pk=modele).first()
        except (ValueError, TypeError, forms.ValidationError):
            return None

    def _inserer_champ(self, nom, champ, apres):
        champs = list(self.fields.items())
        position = next((i + 1 for i, (n, _f) in enumerate(champs) if n == apres), len(champs))
        champs.insert(position, (nom, champ))
        self.fields = type(self.fields)(champs)

    def _ajouter_champs_moteur_embrayage(self):
        from .compatibilite import embrayages_choix, libelle_embrayage, libelle_moteur, moteurs_compatibles
        modele = self._modele_objet()
        moteurs = moteurs_compatibles(modele) if modele else []
        champ_m = forms.ChoiceField(
            label=_("Moteur"), required=False,
            choices=[("", _("— Choisir —"))] + [(str(m.pk), libelle_moteur(m)) for m in moteurs],
            help_text=_("Plusieurs moteurs pour cette variante : choisissez celui du véhicule (les boîtes et embrayages proposés en dépendent), ou liez-le plus tard depuis la fiche."),
        )
        if not self.cascade and len(moteurs) <= 1:
            champ_m.widget = forms.HiddenInput()
            champ_m.help_text = ""
        self._inserer_champ("moteur_vehicule", champ_m, "voiture_modele")
        # la boîte suit le moteur
        if "boite_vitesse" in self.fields:
            champ_b = self.fields.pop("boite_vitesse")
            self._inserer_champ("boite_vitesse", champ_b, "moteur_vehicule")
        embrayages = embrayages_choix(modele) if modele else []
        champ_e = forms.ChoiceField(
            label=_("Embrayage"), required=False,
            choices=[("", _("— Choisir —"))] + [(str(e.pk), libelle_embrayage(e)) for e in embrayages],
            help_text=_("Embrayages possibles avec cette boîte et ce moteur : choisissez celui du véhicule, ou liez-le plus tard depuis la fiche."),
        )
        # Embrayage proposé par la liste en cascade (variantes de la même famille) mais absent des choix de la
        # variante : accepté s'il existe dans le catalogue (référentiel incomplet, ex. Porsche 550)
        soumis = self.data.get(self.add_prefix("embrayage_vehicule")) if self.is_bound else ""
        if soumis and soumis not in {str(e.pk) for e in embrayages}:
            from ..voiture_embrayage.models import VoitureEmbrayage
            e = VoitureEmbrayage.objects.filter(pk=soumis).first() if len(str(soumis)) == 36 else None
            if e is not None:
                champ_e.choices = list(champ_e.choices) + [(str(e.pk), libelle_embrayage(e))]
        if not self.cascade and len(embrayages) <= 1:
            champ_e.widget = forms.HiddenInput()
            champ_e.help_text = ""
        self._inserer_champ("embrayage_vehicule", champ_e, "boite_vitesse" if "boite_vitesse" in self.fields else "moteur_vehicule")

    def _valider_moteur_embrayage(self, cleaned_data):
        """Moteur parmi ceux de la variante ; boîte possible avec ce moteur ; embrayage possible avec boîte et moteur."""
        if "moteur_vehicule" not in self.fields:
            return
        from .compatibilite import boites_pour, embrayages_pour, moteurs_compatibles
        modele = self.modele_impose or cleaned_data.get("voiture_modele")
        if not modele:
            return
        moteurs = moteurs_compatibles(modele)
        valeur = cleaned_data.get("moteur_vehicule") or ""
        if valeur:
            self.moteur_choisi = next((m for m in moteurs if str(m.pk) == str(valeur)), None)
            if self.moteur_choisi is None:
                self.add_error("moteur_vehicule", _("Ce moteur ne correspond pas au modèle choisi."))
                return
        elif len(moteurs) == 1:
            self.moteur_choisi = moteurs[0]
        if self.moteur_choisi and self.boite_choisie:
            if self.boite_choisie.pk not in {b.pk for b in boites_pour(modele, [self.moteur_choisi])}:
                self.add_error("boite_vitesse", _("Cette boîte n'existe pas avec le moteur choisi : choisissez-en une autre "
                                                  "ou laissez « À lier plus tard »."))
                return
        valeur = cleaned_data.get("embrayage_vehicule") or ""
        if valeur:
            possibles = embrayages_pour(modele, [self.boite_choisie] if self.boite_choisie else None,
                                        [self.moteur_choisi] if self.moteur_choisi else None)
            self.embrayage_choisi = next((e for e in possibles if str(e.pk) == str(valeur)), None)
            if self.embrayage_choisi is None:
                # Embrayage de la variante (ou de sa famille) non relié à cette boîte dans le référentiel :
                # le choix de l'utilisateur est gardé (référentiel incomplet, ex. modèles anciens)
                from ..voiture_embrayage.models import VoitureEmbrayage
                self.embrayage_choisi = VoitureEmbrayage.objects.filter(pk=valeur).first()

    def _valider_boite(self, cleaned_data):
        """Boîte obligatoire quand le modèle en propose plusieurs ; elle doit appartenir au modèle."""
        if "boite_vitesse" not in self.fields:
            return
        from ..voiture_boite.choix import boites_compatibles
        modele = self.modele_impose or cleaned_data.get("voiture_modele")
        boites = boites_compatibles(modele)
        valeur = cleaned_data.get("boite_vitesse") or ""
        if not valeur:
            # Plusieurs boîtes et aucune choisie : le véhicule est créé, la boîte sera liée plus tard
            if len(boites) == 1:
                self.boite_choisie = boites[0]
            return
        self.boite_choisie = next((b for b in boites if str(b.pk) == str(valeur)), None)
        if self.boite_choisie is None:
            self.add_error("boite_vitesse", _("Cette boîte ne correspond pas au modèle choisi."))

    def _valider_immatriculation(self, cleaned_data):
        """Contrôle du format selon le pays — seulement si la plaque ou le pays change,
        pour ne pas bloquer les fiches existantes enregistrées avant la validation."""
        immat = cleaned_data.get("immatriculation")
        if not immat:
            return
        pays = cleaned_data.get("pays")
        perso = bool(cleaned_data.get("plaque_personnalisee"))
        inchange = (
            self.instance.pk
            and immat == self.instance.immatriculation
            and pays == self.instance.pays
        )
        if inchange:
            return
        try:
            cleaned_data["immatriculation"] = valider_immatriculation(immat, pays, perso=perso)
        except forms.ValidationError as e:
            self.add_error("immatriculation", e)

    def _valider_plaque_usa(self, cleaned_data):
        """États-Unis : l'État est obligatoire, le comté doit appartenir à l'État. Autre pays : effacés."""
        if "etat_us" not in self.fields:
            return
        from .plaques_usa import PAYS_USA, comtes
        if cleaned_data.get("pays") != PAYS_USA:
            cleaned_data["etat_us"] = ""
            cleaned_data["comte_us"] = ""
            return
        etat = cleaned_data.get("etat_us")
        if not etat:
            self.add_error("etat_us", _("Choisissez l'État de la plaque."))
            return
        comte = cleaned_data.get("comte_us")
        if comte and comte not in comtes(etat) and comte != getattr(self.instance, "comte_us", ""):
            self.add_error("comte_us", _("Ce comté n'appartient pas à l'État choisi."))
            return
        # Comté codé en tête du numéro (Alabama, Idaho, Montana, Nebraska, Dakota du Sud, Wyoming, Hawaï,
        # Mississippi) : comté déduit du numéro s'il manque, sinon contrôle de cohérence (plaques standard
        # seulement : les plaques personnalisées n'ont pas de code de comté)
        from .plaques_usa import comtes_du_numero, controle_numero_comte
        immat = cleaned_data.get("immatriculation") or ""
        if not immat or cleaned_data.get("plaque_personnalisee"):
            return
        if not comte:
            trouves = comtes_du_numero(etat, immat)
            if len(trouves) == 1:
                cleaned_data["comte_us"] = trouves[0]
            return
        inchange = (self.instance.pk and immat == self.instance.immatriculation
                    and comte == getattr(self.instance, "comte_us", "") and etat == getattr(self.instance, "etat_us", ""))
        if not inchange:
            message = controle_numero_comte(etat, comte, immat)
            if message:
                self.add_error("immatriculation", _(message) + " " + _(
                    "Plaque optionnelle ou personnalisée : cochez « Plaque personnalisée »."))

    def _valider_region_plaque(self, cleaned_data):
        """Canada / Mexique : province ou État obligatoire et cohérent avec le pays. Autre pays : effacé."""
        if "region_plaque" not in self.fields:
            return
        from .departements import DEPARTEMENTS
        from .plaques_regions import PAYS_FRANCE, REGIONS
        pays = cleaned_data.get("pays")
        if pays == PAYS_FRANCE:
            # Département sur la bande droite : facultatif
            region = (cleaned_data.get("region_plaque") or "").upper()
            if region and region not in DEPARTEMENTS:
                self.add_error("region_plaque", _("Département inconnu."))
            cleaned_data["region_plaque"] = region
            return
        if pays not in REGIONS:
            cleaned_data["region_plaque"] = ""
            return
        region = cleaned_data.get("region_plaque")
        if not region:
            self.add_error("region_plaque", _("Choisissez la province ou l'État de la plaque."))
        elif region not in REGIONS[pays]:
            self.add_error("region_plaque", _("Cette subdivision n'appartient pas au pays choisi."))

    def clean_numero_vin(self):
        vin = self.cleaned_data.get("numero_vin")

        if vin:
            vin = vin.upper().strip()

            if len(vin) != 17:
                raise forms.ValidationError(_("Le VIN doit contenir 17 caractères."))

            if any(c in INVALID_VIN_CHARS for c in vin):
                raise forms.ValidationError(_("Le VIN contient des caractères interdits (I, O, Q)."))

        return vin

    def clean(self):
        cleaned_data = super().clean()

        # Le modèle doit appartenir à la marque choisie
        marque, modele = cleaned_data.get("voiture_marque"), cleaned_data.get("voiture_modele")
        if marque and modele and modele.voiture_marque_id != marque.pk:
            self.add_error("voiture_modele", _("Ce modèle n'appartient pas à la marque choisie."))

        valider_kilometrage_achat(self, cleaned_data)
        self._valider_boite(cleaned_data)
        self._valider_moteur_embrayage(cleaned_data)
        self._valider_immatriculation(cleaned_data)
        self._valider_plaque_usa(cleaned_data)
        self._valider_region_plaque(cleaned_data)

        vin = cleaned_data.get("numero_vin")
        voiture_marque = cleaned_data.get("voiture_marque")

        if not vin:
            return cleaned_data

        brand = (
            voiture_marque.nom_marque
            if voiture_marque
            else None
        )

        decoder = VinDecoderService(
            vin=vin,
            brand=brand,
        )

        data = decoder.decode()

        annee_production = data.get("production_year")

        if annee_production is not None:
            self.instance.annee_production = annee_production

            cleaned_data["est_apres_2010"] = (
                    annee_production >= 2010
            )
        else:
            self.instance.annee_production = None

        return cleaned_data




    def save(self, commit=True):
        instance = super().save(commit=False)

        if self.user:
            instance.societe = getattr(
                self.user,
                "societe",
                None,
            )

        # -----------------------------------------------------
        # Valeurs calculées dans clean()
        # -----------------------------------------------------

        # annee_production a déjà été placée dans self.instance
        # dans clean(), donc on ne la relit pas depuis cleaned_data.

        instance.est_apres_2010 = self.cleaned_data.get(
            "est_apres_2010",
            instance.est_apres_2010,
        )

        if commit:
            instance.save()

        return instance

# =====================================================================
# DONNÉES FINANCIÈRES (onglet Direction)
# =====================================================================

FINANCE_FIELDS = (
    "etat_achat",
    "date_achat",
    "kilometrage_achat",
    "prix_achat",
    "assurance",
    "taxe_mise_en_circulation",
    "taxe_roulage",
    "nombre_proprietaires",
    "part_proprietaires_pourcent",
)

# Champs financiers facultatifs (non comptés dans « données incomplètes »)
# Usage du véhicule : modifiable avec les données financières (détermine la TVA déductible et la comptabilisation)
FINANCE_FIELDS_USAGE = ("type_utilisation",)

FINANCE_FIELDS_OPTIONNELS = (
    "frais_achat",
    "valeur_revente",
    "kilometrage_creation",
    "consommation_estimee",
    "prix_carburant_estime",
)


class VoitureExemplaireFinanceForm(forms.ModelForm):
    """
    Complète les données financières d'un exemplaire existant.
    Les données d'identification (marque, VIN, km...) ne sont pas modifiables ici.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["valeur_revente"].required = False

    class Meta:
        model = VoitureExemplaire
        fields = FINANCE_FIELDS_USAGE + FINANCE_FIELDS + FINANCE_FIELDS_OPTIONNELS
        labels = {
            "type_utilisation": _("Type d'utilisation"),
            "etat_achat": _("Véhicule acheté"),
            "kilometrage_achat": _("Kilométrage de départ (km)"),
            "prix_achat": _("Prix d'achat (€)"),
            "assurance": _("Assurance annuelle (€)"),
            "taxe_mise_en_circulation": _("Taxe de mise en circulation (€)"),
            "taxe_roulage": _("Taxe de roulage annuelle (€)"),
            "date_achat": _("Date d'achat"),
            "frais_achat": _("Autres frais d'achat (immatriculation, plaques, transport…) (€)"),
            "valeur_revente": _("Valeur de revente (€)"),
            "nombre_proprietaires": _("Nombre de propriétaires"),
            "part_proprietaires_pourcent": _("Part des propriétaires (%)"),
            "kilometrage_creation": _("Kilométrage à la création du véhicule (km)"),
            "consommation_estimee": _("Consommation moyenne (L/100 km)"),
            "prix_carburant_estime": _("Prix approximatif du carburant (€/L TVAC)"),
        }
        help_texts = {
            "kilometrage_creation": _("Premier kilométrage introduit pour le véhicule : fin de la période sans pleins encodés (depuis l'achat). Vide : premier kilométrage connu (pleins, maintenances)."),
            "consommation_estimee": _("Pour estimer le carburant non encodé. Vide : moyenne calculée sur les pleins encodés."),
            "prix_carburant_estime": _("Pour estimer le carburant non encodé. Vide : moyenne des prix mensuels historiques du pays et du carburant entre l'achat et la création du véhicule, sinon prix moyen des pleins encodés, sinon 1,850 €/L."),
            "kilometrage_achat": _("Neuf : 0 km. Occasion : kilométrage du véhicule au moment de l'achat."),
            "valeur_revente": _("Valeur estimée ou prix de revente réel, déduit du coût total. 0 par défaut."),
        }
        widgets = {
            "kilometrage_achat": forms.NumberInput(attrs={"min": "0"}),
            "prix_achat": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "assurance": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "taxe_mise_en_circulation": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "taxe_roulage": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "date_achat": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "frais_achat": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "valeur_revente": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "nombre_proprietaires": forms.NumberInput(attrs={"min": "1", "max": "10"}),
            "part_proprietaires_pourcent": forms.NumberInput(attrs={"step": "0.01", "min": "0", "max": "100"}),
            "kilometrage_creation": forms.NumberInput(attrs={"min": "0"}),
            "consommation_estimee": forms.NumberInput(attrs={"step": "0.01", "min": "0", "placeholder": "8.24"}),
            "prix_carburant_estime": forms.NumberInput(attrs={"step": "0.001", "min": "0", "placeholder": "1.850"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        for name in ("prix_achat", "assurance", "taxe_mise_en_circulation", "taxe_roulage", "frais_achat", "valeur_revente",
                     "consommation_estimee", "prix_carburant_estime"):
            value = cleaned_data.get(name)
            if value is not None and value < 0:
                self.add_error(name, _("Le montant ne peut pas être négatif."))

        # Kilométrage de départ : 0 pour un neuf, obligatoire pour une occasion
        valider_kilometrage_achat(self, cleaned_data)
        km_creation = cleaned_data.get("kilometrage_creation")
        if km_creation is not None and km_creation > (self.instance.kilometres_chassis or 0):
            self.add_error("kilometrage_creation", _("Le kilométrage à la création ne peut pas dépasser le kilométrage actuel (%(km)s km).")
                           % {"km": self.instance.kilometres_chassis or 0})
        # Champ vidé : revient à la valeur par défaut 0
        if cleaned_data.get("valeur_revente") is None:
            cleaned_data["valeur_revente"] = 0
        return cleaned_data



from .models import CoutAnnuelVehicule  # noqa: E402


class CoutAnnuelVehiculeForm(forms.ModelForm):
    class Meta:
        model = CoutAnnuelVehicule
        fields = ["annee", "type_cout", "pays", "libelle", "montant", "date"]
        widgets = {
            "annee": forms.NumberInput(attrs={"min": "1990", "max": "2100", "class": "border rounded px-2 py-1 w-24"}),
            "type_cout": forms.Select(attrs={"class": "border rounded px-2 py-1"}),
            "pays": forms.Select(attrs={"class": "border rounded px-2 py-1"}),
            "libelle": forms.TextInput(attrs={"class": "border rounded px-2 py-1 w-full"}),
            "montant": forms.NumberInput(attrs={"step": "0.01", "min": "0", "class": "border rounded px-2 py-1 w-28"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "border rounded px-2 py-1"}, format="%Y-%m-%d"),
        }

    def clean_montant(self):
        montant = self.cleaned_data.get("montant")
        if montant is not None and montant < 0:
            raise forms.ValidationError(_("Le montant ne peut pas être négatif."))
        return montant


class FinancementVehiculeForm(forms.ModelForm):
    """Financement du véhicule : achat comptant, crédit, leasing financier, renting."""

    class Meta:
        from .models import FinancementVehicule
        model = FinancementVehicule
        fields = [
            "mode", "organisme", "contrat", "date_debut", "valeur_htva", "taux_tva", "tva_deductible",
            "apport", "duree_mois", "taux_interet", "mensualite_htva", "valeur_residuelle",
            "duree_amortissement_annees", "compte_paiement", "remarques",
        ]
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
        }

    # Libellés courts (le texte d'aide détaillé est affiché sous le champ)
    LIBELLES = {
        "organisme": _("Banque / société de leasing"),
        "contrat": _("N° de contrat ou de facture"),
        "date_debut": _("Date d'achat / début du contrat"),
        "valeur_htva": _("Prix du véhicule HTVA"),
        "taux_tva": _("Taux de TVA"),
        "tva_deductible": _("TVA déductible"),
        "apport": _("Apport / premier loyer"),
        "duree_mois": _("Durée"),
        "taux_interet": _("Taux d'intérêt annuel"),
        "mensualite_htva": _("Mensualité / loyer"),
        "valeur_residuelle": _("Option d'achat (fin de contrat)"),
        "duree_amortissement_annees": _("Durée d'amortissement"),
        "compte_paiement": _("Compte de paiement"),
        "remarques": _("Remarques"),
    }
    AIDES = {
        "valeur_htva": _("Prix catalogue remisé, options comprises, hors TVA."),
        "apport": _("Crédit : montant payé comptant (TVAC). Leasing / renting : premier loyer majoré (HTVA)."),
        "mensualite_htva": _("Laisser vide pour la calculer (annuité constante). Obligatoire en renting (HTVA)."),
        "valeur_residuelle": _("Montant HTVA payé pour devenir propriétaire en fin de leasing."),
        "compte_paiement": _("Compte débité des paiements (domiciliation). Vide : banque par défaut."),
    }
    # Unité affichée à droite du champ
    UNITES = {
        "valeur_htva": "€", "apport": "€", "mensualite_htva": "€/mois", "valeur_residuelle": "€",
        "taux_tva": "%", "tva_deductible": "%", "taux_interet": "%", "duree_mois": _("mois"),
        "duree_amortissement_annees": _("ans"),
    }

    def __init__(self, *args, **kwargs):
        societe = kwargs.pop("societe", None)
        tva_auto = kwargs.pop("tva_auto", None)
        duree_auto = kwargs.pop("duree_auto", None)
        super().__init__(*args, **kwargs)
        from compta.models import CompteTresorerie
        self.fields["compte_paiement"].queryset = (
            CompteTresorerie.objects.filter(societe=societe) if societe is not None else CompteTresorerie.objects.none()
        )
        self.fields["compte_paiement"].required = False
        self.fields["compte_paiement"].empty_label = _("— Banque par défaut —")
        self.fields["mode"].widget = forms.RadioSelect(choices=self.fields["mode"].choices)

        for nom, libelle in self.LIBELLES.items():
            if nom in self.fields:
                self.fields[nom].label = libelle
                self.fields[nom].help_text = self.AIDES.get(nom, "")
        montants = {"valeur_htva": "25 000,00", "apport": "0,00", "mensualite_htva": _("calculée"),
                    "valeur_residuelle": "0,00"}
        for nom, exemple in montants.items():
            self.fields[nom].widget.attrs.update({"step": "0.01", "min": "0", "placeholder": exemple,
                                                  "inputmode": "decimal"})
        self.fields["taux_tva"].widget.attrs.update({"step": "0.01", "min": "0", "max": "100"})
        self.fields["taux_interet"].widget.attrs.update({"step": "0.001", "min": "0", "placeholder": "0,000"})
        self.fields["duree_mois"].widget.attrs.update({"min": "1", "max": "120", "placeholder": "48",
                                                       "list": "durees-usuelles"})
        self.fields["tva_deductible"].widget.attrs.update({"step": "1", "min": "0", "max": "100"})
        if tva_auto is not None:
            self.fields["tva_deductible"].widget.attrs["placeholder"] = _("auto : %(t)s") % {"t": f"{tva_auto:.0f}"}
            self.fields["tva_deductible"].help_text = _("Vide = automatique selon l'usage et le pays (%(t)s %%).") % {
                "t": f"{tva_auto:.0f}"}
        self.fields["duree_amortissement_annees"].widget.attrs.update({"min": "1", "max": "20"})
        if duree_auto:
            self.fields["duree_amortissement_annees"].widget.attrs["placeholder"] = _("auto : %(d)s") % {"d": duree_auto}
            self.fields["duree_amortissement_annees"].help_text = _("Vide = durée usuelle du pays (%(d)s ans).") % {
                "d": duree_auto}
        self.fields["organisme"].widget.attrs["placeholder"] = _("ex. BNP Paribas Fortis, Arval, ING Lease…")
        self.fields["contrat"].widget.attrs["placeholder"] = _("ex. LS-2026-00123")
        self.fields["remarques"].widget.attrs["placeholder"] = _("Kilométrage annuel prévu, entretien inclus, pneus…")

    def unite(self, nom):
        return self.UNITES.get(nom, "")

    def clean(self):
        c = super().clean()
        mode = c.get("mode")
        from .models import FinancementVehicule as F
        if mode in (F.Mode.ACHAT, F.Mode.CREDIT, F.Mode.LEASING) and not c.get("valeur_htva"):
            self.add_error("valeur_htva", _("Indiquez la valeur du véhicule HTVA."))
        if mode in (F.Mode.CREDIT, F.Mode.LEASING, F.Mode.RENTING) and not c.get("duree_mois"):
            self.add_error("duree_mois", _("Indiquez la durée du contrat."))
        if mode == F.Mode.RENTING and not c.get("mensualite_htva"):
            self.add_error("mensualite_htva", _("Indiquez le loyer mensuel HTVA."))
        if mode == F.Mode.LEASING and c.get("valeur_htva") and (c.get("valeur_residuelle") or 0) > c["valeur_htva"]:
            self.add_error("valeur_residuelle", _("L'option d'achat ne peut pas dépasser la valeur du véhicule."))
        return c
