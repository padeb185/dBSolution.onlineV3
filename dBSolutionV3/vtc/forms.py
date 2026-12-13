import os

from django import forms
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from . import reglementation as reg
from .models import ChauffeurVTC, DocumentVTC, ExploitantVTC, PlateformeVTC, ReleveVTC, VehiculeVTC, r2

CLASSE = "border rounded px-3 py-2 w-full"
DATE = {"type": "date"}
EXTENSIONS = (".pdf", ".jpg", ".jpeg", ".png")
TAILLE_MAX = 10 * 1024 * 1024


class Style:
    def styler(self):
        for nom, champ in self.fields.items():
            w = champ.widget
            if isinstance(w, (forms.CheckboxInput,)):
                continue
            if isinstance(w, forms.DateInput):
                w.input_type = "date"
                w.format = "%Y-%m-%d"
            w.attrs.setdefault("class", CLASSE)
            if isinstance(w, forms.Textarea):
                w.attrs.setdefault("rows", 3)


class ExploitantForm(Style, forms.ModelForm):
    class Meta:
        model = ExploitantVTC
        fields = ["numero_registre", "autorite", "date_inscription", "date_expiration", "region", "taxe_vehicule",
                  "regime_tva", "taux_reduit", "hebesatz", "remarques"]
        widgets = {"date_inscription": forms.DateInput(), "date_expiration": forms.DateInput()}

    def __init__(self, *args, code_pays="", **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["numero_registre"].label = reg.nom_registre(code_pays)
        pays = (code_pays or "").upper()
        if pays != "BE":
            self.fields.pop("region")
            self.fields.pop("regime_tva")
        if pays != "DE":
            self.fields.pop("hebesatz")
        if pays not in ("BE", "FR"):
            self.fields.pop("taux_reduit")
        self.styler()


class ChauffeurForm(Style, forms.ModelForm):
    class Meta:
        model = ChauffeurVTC
        fields = ["nom", "prenom", "telephone", "email", "utilisateur", "date_entree", "date_sortie",
                  "remuneration", "taux_redevance", "montant_redevance", "periodicite_redevance",
                  "vehicule_habituel", "actif", "remarques"]
        widgets = {"date_entree": forms.DateInput(), "date_sortie": forms.DateInput()}

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        Utilisateur = get_user_model()
        deja = ChauffeurVTC.objects.filter(societe=societe, utilisateur__isnull=False)
        if self.instance.pk:
            deja = deja.exclude(pk=self.instance.pk)
        self.fields["utilisateur"].queryset = (Utilisateur.objects.filter(societe=societe, is_active=True)
                                               .exclude(pk__in=deja.values("utilisateur"))
                                               .order_by("nom", "prenom"))
        self.fields["utilisateur"].label_from_instance = lambda u: f"{u.prenom} {u.nom} ({u.get_role_display()})"
        self.fields["utilisateur"].empty_label = _("Aucun (pas d'accès au logiciel)")
        self.fields["vehicule_habituel"].queryset = (VehiculeVTC.objects.filter(societe=societe)
                                                     .select_related("voiture_exemplaire__voiture_marque",
                                                                     "voiture_exemplaire__voiture_modele"))
        self.styler()

    def clean(self):
        cleaned = super().clean()
        mode = cleaned.get("remuneration")
        if mode == ChauffeurVTC.Remuneration.REDEVANCE_POURCENT and cleaned.get("taux_redevance") is None:
            self.add_error("taux_redevance", _("Indiquez le pourcentage de la redevance."))
        if mode == ChauffeurVTC.Remuneration.REDEVANCE_FIXE and cleaned.get("montant_redevance") is None:
            self.add_error("montant_redevance", _("Indiquez le montant de la redevance."))
        t = cleaned.get("taux_redevance")
        if t is not None and not (0 <= t <= 100):
            self.add_error("taux_redevance", _("Le taux doit être compris entre 0 et 100 %."))
        return cleaned


class VehiculeForm(Style, forms.ModelForm):
    class Meta:
        model = VehiculeVTC
        fields = ["voiture_exemplaire", "numero_licence", "date_debut", "date_fin", "actif", "remarques"]
        widgets = {"date_debut": forms.DateInput(), "date_fin": forms.DateInput()}

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        deja = VehiculeVTC.objects.filter(societe=societe)
        if self.instance.pk:
            deja = deja.exclude(pk=self.instance.pk)
        qs = (VoitureExemplaire.objects.filter(societe=societe)
              .exclude(pk__in=deja.values("voiture_exemplaire"))
              .select_related("voiture_marque", "voiture_modele"))
        from django.db.models import Case, IntegerField, Value, When
        qs = qs.annotate(_vtc=Case(When(type_utilisation="vtc", then=Value(0)), default=Value(1),
                                   output_field=IntegerField())).order_by("_vtc", "immatriculation")
        champ = self.fields["voiture_exemplaire"]
        champ.queryset = qs
        champ.label_from_instance = lambda ex: (
            f"{ex.immatriculation or '—'} – {ex.voiture_marque} "
            f"{getattr(ex.voiture_modele, 'nom_modele', '') or ''} ({ex.get_type_utilisation_display()})")
        if self.instance.pk:
            champ.disabled = True
        self.styler()


class PlateformeForm(Style, forms.ModelForm):
    class Meta:
        model = PlateformeVTC
        fields = ["nom", "type_plateforme", "taux_commission", "autoliquidation", "actif"]

    def __init__(self, *args, societe=None, **kwargs):
        self.societe = societe
        super().__init__(*args, **kwargs)
        self.styler()

    def clean_nom(self):
        nom = (self.cleaned_data.get("nom") or "").strip()
        qs = PlateformeVTC.objects.filter(societe=self.societe, nom__iexact=nom)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(_("Cette plateforme existe déjà."))
        return nom

    def clean_taux_commission(self):
        t = self.cleaned_data.get("taux_commission")
        if t is not None and not (0 <= t <= 100):
            raise forms.ValidationError(_("Le taux doit être compris entre 0 et 100 %."))
        return t


class DocumentForm(Style, forms.ModelForm):
    type_document = forms.ChoiceField(label=_("Type de document"))

    class Meta:
        model = DocumentVTC
        fields = ["cible", "chauffeur", "vehicule", "type_document", "libelle", "numero", "autorite",
                  "date_delivrance", "date_expiration", "fichier", "remarques"]
        widgets = {"date_delivrance": forms.DateInput(), "date_expiration": forms.DateInput(),
                   "fichier": forms.ClearableFileInput(attrs={"accept": ".pdf,.jpg,.jpeg,.png"})}

    def __init__(self, *args, societe=None, code_pays="", **kwargs):
        super().__init__(*args, **kwargs)
        self.code_pays = code_pays
        self.fields["type_document"].choices = [("", "—")] + [
            (str(reg.dict_cibles()[cible]), [(c, l) for c, l in reg.choix_types(code_pays, cible) if c != reg.AUTRE])
            for cible in (reg.CHAUFFEUR, reg.VEHICULE, reg.EXPLOITANT)
        ] + [(reg.AUTRE, reg.AUTRE_DOC[2])]
        self.fields["chauffeur"].queryset = ChauffeurVTC.objects.filter(societe=societe)
        self.fields["vehicule"].queryset = (VehiculeVTC.objects.filter(societe=societe)
                                            .select_related("voiture_exemplaire__voiture_marque",
                                                            "voiture_exemplaire__voiture_modele"))
        self.styler()
        self.fields["fichier"].widget.attrs["class"] = "text-sm"

    def clean_fichier(self):
        f = self.cleaned_data.get("fichier")
        if f and hasattr(f, "content_type"):  # fichier nouvellement téléversé
            if os.path.splitext(f.name)[1].lower() not in EXTENSIONS:
                raise forms.ValidationError(_("Formats acceptés : PDF, JPG, PNG."))
            if f.size > TAILLE_MAX:
                raise forms.ValidationError(_("Fichier trop volumineux (10 Mo maximum)."))
        return f

    def clean(self):
        cleaned = super().clean()
        cible = cleaned.get("cible")
        type_doc = cleaned.get("type_document")
        if cible == reg.CHAUFFEUR:
            cleaned["vehicule"] = None
            if not cleaned.get("chauffeur"):
                self.add_error("chauffeur", _("Choisissez le chauffeur."))
        elif cible == reg.VEHICULE:
            cleaned["chauffeur"] = None
            if not cleaned.get("vehicule"):
                self.add_error("vehicule", _("Choisissez le véhicule."))
        else:
            cleaned["chauffeur"] = cleaned["vehicule"] = None
        if type_doc == reg.AUTRE:
            if not (cleaned.get("libelle") or "").strip():
                self.add_error("libelle", _("Indiquez l'intitulé du document."))
        elif type_doc and cible:
            codes = {c for c, _l in reg.choix_types(self.code_pays, cible)}
            if type_doc not in codes:
                self.add_error("type_document", _("Ce type de document ne concerne pas cette cible."))
        d1, d2 = cleaned.get("date_delivrance"), cleaned.get("date_expiration")
        if d1 and d2 and d2 < d1:
            self.add_error("date_expiration", _("La date d'expiration précède la date de délivrance."))
        return cleaned


class ReleveForm(Style, forms.ModelForm):
    class Meta:
        model = ReleveVTC
        fields = ["chauffeur", "vehicule", "plateforme", "date_debut", "date_fin", "reference", "nb_courses", "km",
                  "montant_brut", "tva", "commission", "pourboires", "redevance", "remarques"]
        widgets = {"date_debut": forms.DateInput(), "date_fin": forms.DateInput()}

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        actuel = lambda champ: getattr(self.instance, f"{champ}_id", None)
        ch = ChauffeurVTC.objects.filter(societe=societe)
        self.fields["chauffeur"].queryset = ch.filter(Q(actif=True) | Q(pk=actuel("chauffeur")))
        ve = VehiculeVTC.objects.filter(societe=societe).select_related("voiture_exemplaire__voiture_marque",
                                                                         "voiture_exemplaire__voiture_modele")
        self.fields["vehicule"].queryset = ve.filter(Q(actif=True) | Q(pk=actuel("vehicule")))
        self.societe = societe
        self._plateformes(societe, actuel("plateforme"))
        self.fields["commission"].required = False
        self.fields["tva"].required = False
        self.fields["pourboires"].required = False
        self.fields["commission"].help_text = _("Vide : calculée avec la commission habituelle de la plateforme.")
        self.styler()

    PREFIXE = "cat:"
    DIRECT = "__direct__"

    def _plateformes(self, societe, actuelle):
        """
        Liste peuplée : plateformes enregistrées, puis celles du catalogue pour le pays de la société et les autres
        (vtc.plateformes_catalogue) ; une plateforme du catalogue est créée à l'enregistrement du relevé.
        """
        from core.pays import pays_societe
        from .plateformes_catalogue import proposees
        champ = self.fields["plateforme"]
        pl = list(PlateformeVTC.objects.filter(societe=societe).filter(Q(actif=True) | Q(pk=actuelle)))
        noms = list(PlateformeVTC.objects.filter(societe=societe).values_list("nom", flat=True))
        du_pays, autres = proposees(pays_societe(societe) if societe is not None else "", noms)
        direct = str(_("Clients directs"))
        choix = [("", "---------")]
        if pl:
            choix.append((str(_("Vos plateformes")), [(str(p.pk), p.nom) for p in pl]))
        nouvelles = [(self.PREFIXE + n, n) for n in du_pays]
        if not any(n.lower() == direct.lower() for n in noms):
            nouvelles.append((self.DIRECT, direct))
        if nouvelles:
            choix.append((str(_("Plateformes courantes (ajoutées à l'enregistrement)")), nouvelles))
        if autres:
            choix.append((str(_("Autres plateformes")), [(self.PREFIXE + n, n) for n in autres]))
        self.fields["plateforme"] = forms.ChoiceField(
            label=champ.label, required=False, choices=choix, help_text=champ.help_text,
            widget=forms.Select(attrs=champ.widget.attrs))

    def clean_plateforme(self):
        from .plateformes_catalogue import CATALOGUE, type_de
        v = self.cleaned_data.get("plateforme") or ""
        if not v:
            return None
        if v == self.DIRECT or v.startswith(self.PREFIXE):
            if v == self.DIRECT:
                nom, type_p = str(_("Clients directs")), PlateformeVTC.Type.DIRECT
            else:
                demande = v[len(self.PREFIXE):]
                nom = next((n for n, _t, _p in CATALOGUE if n.lower() == demande.lower()), None)
                if nom is None:
                    raise forms.ValidationError(_("Plateforme inconnue."))
                type_p = type_de(nom)
            p = PlateformeVTC.objects.filter(societe=self.societe, nom__iexact=nom).first()
            from .plateformes_catalogue import autoliquidee
            return p or PlateformeVTC(societe=self.societe, nom=nom, type_plateforme=type_p,
                                      autoliquidation=autoliquidee(nom))
        p = PlateformeVTC.objects.filter(societe=self.societe, pk=v).first() if v.isdigit() else None
        if p is None:
            raise forms.ValidationError(_("Plateforme inconnue."))
        return p

    def save(self, commit=True):
        p = self.cleaned_data.get("plateforme")
        if p is not None and p.pk is None:          # plateforme du catalogue choisie : créée maintenant
            p.save()
            self.instance.plateforme = p
        return super().save(commit=commit)

    def clean(self):
        cleaned = super().clean()
        d1, d2 = cleaned.get("date_debut"), cleaned.get("date_fin")
        if d1 and d2 and d2 < d1:
            self.add_error("date_fin", _("La date de fin précède la date de début."))
        brut = cleaned.get("montant_brut")
        plateforme = cleaned.get("plateforme")
        if cleaned.get("commission") is None:
            cleaned["commission"] = (r2(brut * plateforme.taux_commission / 100)
                                     if brut is not None and plateforme and plateforme.taux_commission is not None
                                     else r2(0))
        for champ in ("tva", "pourboires"):
            if cleaned.get(champ) is None:
                cleaned[champ] = r2(0)
        for champ in ("montant_brut", "tva", "commission", "pourboires", "redevance"):
            v = cleaned.get(champ)
            if v is not None and v < 0:
                self.add_error(champ, _("Montant négatif interdit."))
        if not cleaned.get("vehicule") and cleaned.get("chauffeur") and cleaned["chauffeur"].vehicule_habituel_id:
            cleaned["vehicule"] = cleaned["chauffeur"].vehicule_habituel
        return cleaned
