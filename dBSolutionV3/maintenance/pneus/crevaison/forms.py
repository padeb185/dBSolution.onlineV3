from decimal import Decimal

from django import forms
from maintenance.obligatoires import ChampsObligatoiresMaintenanceMixin
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from maindoeuvre.models import MainDoeuvre
from maintenance.choices import RouesSerrageEtat

from .models import Crevaison, RoueCrevaison, SolutionCrevaison


def dimension_pneu(pneu):
    """« 225/45 R17 94Y » (ZR : « 245/35 ZR20 95Y ») d'après un pneu du référentiel ou du véhicule."""
    if pneu is None:
        return ""
    vitesse = (pneu.indice_vitesse or "").strip()
    zr = vitesse.startswith("ZR")
    from voiture.voiture_pneus.dimension import dimension
    taille = dimension(pneu.pneus_largeur, pneu.pneus_hauteur, pneu.pneus_jante, vitesse,
                       pneu.indice_charge or "", zr=zr)
    indices = f"{pneu.indice_charge or ''}{vitesse.replace('ZR', '').strip()}"
    return f"{taille} {indices}".strip()


def libelle_pneu(pneu):
    """« Pilot Sport 5 – 225/45 R17 94Y XL (AO) » : nom, taille, indices et homologation."""
    morceaux = [pneu.nom_type or pneu.get_type_pneus_display(), "–", dimension_pneu(pneu)]
    if getattr(pneu, "numero_oem", ""):
        morceaux.append(f"({pneu.numero_oem})")
    return " ".join(m for m in morceaux if m)


def pneus_montes(exemplaire):
    """{"avant": pneu, "arriere": pneu} : pneus du train monté (sinon pneus liés au véhicule)."""
    if exemplaire is None:
        return {"avant": None, "arriere": None}
    from voiture.voiture_pneus.models import TrainPneus
    from voiture.voiture_pneus.services_trains import train_monte
    res = {}
    for position, secours in ((TrainPneus.Position.AVANT, "pneu_avant"), (TrainPneus.Position.ARRIERE, "pneu_arriere")):
        train = train_monte(exemplaire, position)
        res[position] = (train.voiture_pneus if train and train.voiture_pneus_id else None) or getattr(exemplaire, secours)
    return res


def essieu_de_la_roue(roue):
    return "avant" if roue in (RoueCrevaison.AVG, RoueCrevaison.AVD) else (
        "arriere" if roue in (RoueCrevaison.ARG, RoueCrevaison.ARD) else None)


class SelectPneu(forms.Select):
    """Options marquées data-fabricant / data-dimension (filtre par manufacturier côté navigateur)."""

    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex=subindex, attrs=attrs)
        pneu = getattr(value, "instance", None)
        if pneu is not None:
            option["attrs"]["data-fabricant"] = pneu.manufacturier
            option["attrs"]["data-dimension"] = dimension_pneu(pneu)
        return option




class CrevaisonForm(ChampsObligatoiresMaintenanceMixin, forms.ModelForm):
    temps_heures = forms.IntegerField(required=False, min_value=0)
    temps_minutes = forms.IntegerField(required=False, min_value=0, max_value=59)

    # Remplacement : même pneu que celui monté sur l'essieu, ou autre pneu (manufacturier → gamme, taille, indices)
    choix_pneu = forms.ChoiceField(
        required=False,
        label=_("Pneu de remplacement"),
        choices=[("MEME", _("Même pneu que le pneu monté")), ("AUTRE", _("Autre pneu"))],
        initial="MEME",
        widget=forms.RadioSelect,
    )

    kilometrage_variation = forms.IntegerField(
        required=False,
        label=_("Variation du kilométrage"),
        widget=forms.NumberInput(attrs={"readonly": "readonly", "class": "input"}),
    )

    class Meta:
        model = Crevaison
        exclude = [
            "voiture_exemplaire",
            "maintenance",
            "kilometres_boite",
            "kilometres_moteur",
            "kilometres_embrayage",
            "kilometres_boite_rollback",
            "kilometres_moteur_rollback",
            "kilometres_embrayage_rollback",
        ]
        widgets = {
            "kilometres_chassis": forms.NumberInput(
                attrs={
                    "readonly": "readonly",
                    "class": "bg-gray-100 cursor-not-allowed",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        self.exemplaire = kwargs.pop("exemplaire", None)
        super().__init__(*args, **kwargs)

        # Le véhicule doit être connu pour la validation du modèle (Crevaison.clean)
        if self.exemplaire is not None:
            self.instance.voiture_exemplaire = self.exemplaire

        # Crevaison : widgets
        for nom in ("reparation_prix", "pneu_prix", "valve_prix", "masses_prix"):
            if nom in self.fields:
                self.fields[nom].widget.attrs.update({"step": "0.01", "min": "0", "inputmode": "decimal"})
        if "pression_bar" in self.fields:
            self.fields["pression_bar"].widget.attrs.update({"step": "0.05", "min": "0", "inputmode": "decimal"})
        if "remarques" in self.fields:
            self.fields["remarques"].widget = forms.Textarea(attrs={"rows": 3})
        # Pneus montés (train actif) et choix du pneu de remplacement
        self.pneus_montes = pneus_montes(self.exemplaire)
        if "pneu_nouveau" in self.fields:
            from voiture.voiture_pneus.models import VoiturePneus
            champ = self.fields["pneu_nouveau"]
            champ.queryset = VoiturePneus.objects.order_by("manufacturier", "nom_type", "pneus_jante",
                                                           "pneus_largeur", "pneus_hauteur", "indice_charge")
            champ.label_from_instance = libelle_pneu
            champ.widget = SelectPneu(choices=champ.choices)
            champ.label = _("Pneu (gamme, taille, indices)")
            champ.help_text = _("Choisissez d'abord le manufacturier : la liste ne montre que ses pneus.")
        if self.instance.pk and self.instance.pneu_nouveau_id:
            monte = self.pneus_montes.get(essieu_de_la_roue(self.instance.roue))
            self.fields["choix_pneu"].initial = "MEME" if monte and monte.pk == self.instance.pneu_nouveau_id else "AUTRE"
        # Choix en boutons radio (solution et type de réparation)
        if "solution" in self.fields:
            self.fields["solution"].widget = forms.RadioSelect(choices=self.fields["solution"].choices)
        if "type_reparation" in self.fields:
            self.fields["type_reparation"].widget = forms.RadioSelect(
                choices=[c for c in self.fields["type_reparation"].choices if c[0]])

        # Le kilométrage "avant" est affiché mais jamais modifiable
        if "kilometres_chassis" in self.fields:
            self.fields["kilometres_chassis"].disabled = True

        # =========================
        # VARIATION KILOMÉTRAGE
        # =========================
        variation = 0
        if (
            self.instance.pk
            and self.instance.kilometrage_crevaison is not None
        ):
            variation = (
                self.instance.kilometrage_crevaison
                - (self.instance.kilometres_chassis or 0)
            )
        self.fields["kilometrage_variation"].initial = variation

        # =========================
        # MAIN D'ŒUVRE
        # =========================
        if "main_oeuvre" in self.fields:
            self.fields["main_oeuvre"].queryset = MainDoeuvre.objects.select_related(
                "utilisateur"
            ).filter(utilisateur__is_active=True)
            self.fields["main_oeuvre"].widget.attrs.update({"class": "input"})

        if self.instance.main_oeuvre_id:
            mo = self.instance.main_oeuvre
            self.fields["temps_heures"].initial = mo.heures
            self.fields["temps_minutes"].initial = mo.minutes
            if "taux_horaire" in self.fields:
                self.fields["taux_horaire"].initial = mo.taux_horaire

    # ======================================================
    # VALIDATIONS
    # ======================================================
    def clean_kilometrage_crevaison(self):
        km = self.cleaned_data.get("kilometrage_crevaison")

        if km is None or not self.exemplaire:
            return km

        # Création : comparaison au véhicule.
        # Modification : comparaison au kilométrage figé avant ce contrôle.
        if self.instance.pk:
            minimum = self.instance.kilometres_chassis or 0
        else:
            minimum = self.exemplaire.kilometres_chassis or 0

        if km < minimum:
            raise ValidationError(
                _("Le kilométrage ne peut pas être inférieur à %(km)s km.")
                % {"km": minimum}
            )
        return km

    @property
    def pneus_montes_json(self):
        """Pour le formulaire : {"avant": {"libelle": …}, "arriere": …} (pneu monté affiché selon la roue)."""
        return {pos: ({"id": str(p.pk), "libelle": f"{p.get_manufacturier_display()} {libelle_pneu(p)}"} if p else None)
                for pos, p in self.pneus_montes.items()}

    def clean(self):
        cleaned = super().clean()
        solution = cleaned.get("solution")
        if solution not in (SolutionCrevaison.REMPLACEMENT_1, SolutionCrevaison.REMPLACEMENT_2):
            return cleaned
        from maintenance.choices import FabricantPneus
        choix = cleaned.get("choix_pneu") or "MEME"
        if choix == "MEME":
            monte = self.pneus_montes.get(essieu_de_la_roue(cleaned.get("roue")))
            if monte is None:
                self.add_error("choix_pneu", _("Aucun pneu monté connu pour cette roue : choisissez « Autre pneu »."))
                return cleaned
            cleaned["pneu_nouveau"] = monte
            cleaned["pneu_fabricant"] = monte.manufacturier
            cleaned["pneu_dimension"] = dimension_pneu(monte)
        else:
            pneu = cleaned.get("pneu_nouveau")
            if pneu is not None:
                cleaned["pneu_fabricant"] = pneu.manufacturier
                if not cleaned.get("pneu_dimension"):
                    cleaned["pneu_dimension"] = dimension_pneu(pneu)
            if cleaned.get("pneu_fabricant") in (None, "", FabricantPneus.CHOISIR):
                self.add_error("pneu_fabricant", _("Choisissez le manufacturier du nouveau pneu."))
            elif pneu is None and not cleaned.get("pneu_dimension"):
                self.add_error("pneu_nouveau", _("Choisissez le pneu ou indiquez sa dimension."))
        # valeurs reportées sur l'instance (le ModelForm les a déjà copiées avant clean())
        for champ in ("pneu_nouveau", "pneu_fabricant", "pneu_dimension"):
            if champ in cleaned:
                setattr(self.instance, champ, cleaned[champ])
        return cleaned

    def clean_serrage_roues(self):
        serrage_roues = self.cleaned_data.get("serrage_roues")

        if serrage_roues != RouesSerrageEtat.FAIT:
            raise ValidationError(
                _("Vous devez confirmer que le serrage des roues est FAIT avant de valider.")
            )
        return serrage_roues

    # ======================================================
    # SAUVEGARDE
    # ======================================================
    def save(self, commit=True):
        instance = super().save(commit=False)

        if self.exemplaire is not None:
            instance.voiture_exemplaire = self.exemplaire

        # -------- MAIN D'ŒUVRE --------
        heures = self.cleaned_data.get("temps_heures") or 0
        minutes = self.cleaned_data.get("temps_minutes") or 0
        taux_horaire = self.cleaned_data.get("taux_horaire")
        total_minutes = heures * 60 + minutes

        main = instance.main_oeuvre
        if main:
            main.temps_minutes = total_minutes
            if taux_horaire is not None:
                main.taux_horaire = taux_horaire
            main.save(update_fields=["temps_minutes", "taux_horaire"])
        else:
            main = MainDoeuvre.objects.create(
                utilisateur=self.user,
                temps_minutes=total_minutes,
                taux_horaire=taux_horaire or Decimal("50.00"),
            )
            instance.main_oeuvre = main

        if commit:
            instance.save()
            self.save_m2m()

        return instance
