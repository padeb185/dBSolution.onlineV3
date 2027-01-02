"""Comptes annuels belges (bilan + compte de résultats) et opérations diverses."""
from decimal import Decimal

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext as _, gettext_lazy
from django.views.decorators.cache import never_cache

from .bilan import SAISIE, comptes_annuels, detail_resultat, libelle_rubrique, presentation, reference_pour
from .bilan_ue import PAYS as PAYS_UE, detail_resultat_ue, impots_ue as calcul_impots_ue, presentation_ue, texte_norme
from .models import COMPTES_CONTREPARTIE, BilanReference, LigneOperationDiverse, OperationDiverse
from .views import _autorise, _log, _refus

ZERO = Decimal("0.00")


def _annee(request):
    try:
        return int(request.GET.get("annee") or timezone.localdate().year)
    except ValueError:
        return timezone.localdate().year


def _schema(request, societe, annee):
    """Schéma demandé (?schema=), sinon celui du dernier bilan de référence, sinon abrégé."""
    demande = (request.GET.get("schema") or "").upper()
    if demande in BilanReference.Schema.values:
        return demande
    ref = reference_pour(societe, annee)
    return ref.schema if ref else BilanReference.Schema.ABREGE


def _decimal_get(request, nom):
    """Paramètre décimal facultatif de l'URL (?taux_cantonal=8.5), sinon None."""
    try:
        v = Decimal(str(request.GET.get(nom, "")).replace(",", "."))
    except Exception:
        return None
    return v if v >= 0 else None


def _hebesatz(request, societe):
    """Hebesatz : ?hebesatz=, sinon celui de l'exploitant VTC de la société s'il est renseigné, sinon None (défaut)."""
    v = _decimal_get(request, "hebesatz")
    if v is not None:
        return v
    try:
        from vtc.models import ExploitantVTC
        e = ExploitantVTC.objects.exclude(hebesatz=None).first()
        return e.hebesatz if e else None
    except Exception:
        return None


def _contexte_bilan(request, annee):
    societe = request.user.societe
    schema = _schema(request, societe, annee)
    n, n1 = comptes_annuels(societe, annee), comptes_annuels(societe, annee - 1)
    from core.pays import pays_societe
    pays = pays_societe(societe)
    impots = None
    impots_uk = None
    impots_europe, norme_texte = None, ""
    impots_pays_bas = autos_pays_bas = impots_luxembourg = impots_espagne = impots_italie = impots_grece = impots_suisse = impots_allemagne = None
    if pays == "DE":
        # Jahresabschluss allemand : Bilanz § 266 HGB, GuV § 275 al. 2 (ou § 276 pour le schéma abrégé)
        from .bilan_hgb import detail_resultat_hgb, presentation_hgb
        actif, passif, resultats = presentation_hgb(n, n1, schema)
        detail = detail_resultat_hgb(n, n1, pays)
        norme = "HGB"
        from .bilan_hgb import impots_hgb
        impots_allemagne = impots_hgb(n, _hebesatz(request, societe))
    elif pays == "GB":
        # Royaume-Uni : Companies Act 2006 (balance sheet format 1, P&L format 2), Corporation Tax estimée
        from .bilan_gb import detail_resultat_gb, impots_gb, presentation_gb
        actif, passif, resultats = presentation_gb(n, n1, schema)
        detail = detail_resultat_gb(n, n1, pays)
        norme = "UKGAAP"
        impots_uk = impots_gb(n)
    elif pays == "NL":
        # Pays-Bas : jaarrekening titel 9 boek 2 BW (W&V categoriaal), vennootschapsbelasting estimée,
        # voitures de société (bijtelling, btw privégebruik)
        from .auto_nl import voitures_societe
        from .bilan_nl import detail_resultat_nl, impots_nl as calcul_impots_nl, presentation_nl
        actif, passif, resultats = presentation_nl(n, n1, schema)
        detail = detail_resultat_nl(n, n1, pays)
        norme = "NLGAAP"
        impots_pays_bas = calcul_impots_nl(n)
        autos_pays_bas = voitures_societe(societe, annee)
    elif pays == "LU":
        # Luxembourg : bilan et compte de profits et pertes (loi du 19 décembre 2002, PCN), IRC + fonds pour
        # l'emploi + ICC estimés
        from .bilan_lu import detail_resultat_lu, impots_lu as calcul_impots_lu, presentation_lu
        actif, passif, resultats = presentation_lu(n, n1, schema)
        detail = detail_resultat_lu(n, n1, pays)
        norme = "LUX"
        impots_luxembourg = calcul_impots_lu(n)
    elif pays == "GR":
        # Grèce : ισολογισμός et κατάσταση αποτελεσμάτων κατά είδος (ν. 4308/2014, παράρτημα Β), impôt 22 % estimé
        from .bilan_gr import detail_resultat_gr, impots_gr as calcul_impots_gr, presentation_gr
        actif, passif, resultats = presentation_gr(n, n1, schema)
        detail = detail_resultat_gr(n, n1, pays)
        norme = "ELP"
        impots_grece = calcul_impots_gr(n)
    elif pays == "CH":
        # Suisse : bilan (art. 959a CO) et compte de résultat par nature (art. 959b al. 2 CO), IFD et impôts cantonaux
        from .bilan_ch import detail_resultat_ch, impots_ch as calcul_impots_ch, presentation_ch
        actif, passif, resultats = presentation_ch(n, n1, schema)
        detail = detail_resultat_ch(n, n1, pays)
        norme = "CO"
        impots_suisse = calcul_impots_ch(n, _decimal_get(request, "taux_cantonal"))
    elif pays == "IT":
        # Italie : bilancio d'esercizio (stato patrimoniale art. 2424, conto economico art. 2425 c.c. ; forma
        # abbreviata art. 2435-bis), IRES et IRAP estimées
        from .bilan_it import detail_resultat_it, impots_it as calcul_impots_it, presentation_it
        actif, passif, resultats = presentation_it(n, n1, schema)
        detail = detail_resultat_it(n, n1, pays)
        norme = "ITGAAP"
        impots_italie = calcul_impots_it(n)
    elif pays == "ES":
        # Espagne : balance et cuenta de pérdidas y ganancias (modèle PGC PYMES), Impuesto sobre Sociedades estimé
        from .bilan_es import detail_resultat_es, impots_es as calcul_impots_es, presentation_es
        actif, passif, resultats = presentation_es(n, n1, schema)
        detail = detail_resultat_es(n, n1, pays)
        norme = "PGC_ES"
        impots_espagne = calcul_impots_es(n, n1, annee)
    elif pays == "US":
        # US GAAP : Balance Sheet classé et Income Statement multi-step, impôts fédéral + État estimés
        from core.pays import etat_societe
        from .bilan_us import detail_resultat_us, impots_us, presentation_us
        actif, passif, resultats = presentation_us(n, n1, schema)
        detail = detail_resultat_us(n, n1, pays)
        norme = "USGAAP"
        impots = impots_us(n, etat_societe(societe))
    elif pays in PAYS_UE:
        # Autriche (UGB), Portugal (SNC) : modèles décrits par des tableaux, impôt des sociétés estimé
        actif, passif, resultats = presentation_ue(n, n1, schema, pays)
        detail = detail_resultat_ue(n, n1, pays)
        norme, norme_texte = PAYS_UE[pays]["norme"], texte_norme(pays)
        impots_europe = calcul_impots_ue(n, annee, pays)
    else:
        actif, passif, resultats = presentation(n, n1, schema)
        detail = detail_resultat(n, n1)
        norme = "BNB"
    return {
        "norme": norme, "norme_texte": norme_texte, "impots_ue": impots_europe, "pays": pays, "impots_us": impots, "impots_gb": impots_uk,
        "impots_nl": impots_pays_bas, "autos_nl": autos_pays_bas, "impots_lu": impots_luxembourg,
        "impots_es": impots_espagne, "impots_it": impots_italie,
        "impots_gr": impots_grece, "impots_ch": impots_suisse, "impots_de": impots_allemagne,
        "schema": schema, "schemas": BilanReference.Schema.choices,
        "schema_libelle": BilanReference.Schema(schema).label,
        "reference": n.get("reference"), "source": n.get("source"),
        "annee": annee, "annee_precedente": annee - 1, "societe": societe,
        "actif": actif, "passif": passif, "resultats": resultats,
        "detail_resultat": detail,
        "n": n, "n1": n1, "ecart": n["totaux"]["ecart"],
        "equilibre": abs(n["totaux"]["ecart"]) < Decimal("0.01"),
        "annees": range(timezone.localdate().year - 6, timezone.localdate().year + 1),
        "date_export": timezone.now(),
    }


@never_cache
@login_required
def bilan(request):
    if not _autorise(request.user):
        return _refus(request)
    if getattr(request.user.societe, "est_independant", False):
        # Indépendant (personne physique) : comptabilité simplifiée, pas de comptes annuels au schéma BNB
        return redirect("compta:independant")
    return render(request, "compta/bilan/bilan.html", _contexte_bilan(request, _annee(request)))


@login_required
def bilan_pdf(request):
    if not _autorise(request.user):
        return _refus(request)
    from weasyprint import HTML
    annee = _annee(request)
    html = render_to_string("compta/bilan/bilan_pdf.html", _contexte_bilan(request, annee), request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{_("Comptes_annuels")}_{annee}_{_("indicatif")}.pdf"'
    return response


# ==================================================================
# OPÉRATIONS DIVERSES
# ==================================================================
class OperationDiverseForm(forms.ModelForm):
    class Meta:
        model = OperationDiverse
        fields = ["journal", "date", "piece", "libelle"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class LigneODForm(forms.ModelForm):
    class Meta:
        model = LigneOperationDiverse
        fields = ["compte", "libelle", "debit", "credit"]
        widgets = {
            "compte": forms.TextInput(attrs={"list": "comptes-pcmn", "class": "border rounded px-2 py-1 w-28 font-mono"}),
            "libelle": forms.TextInput(attrs={"class": "border rounded px-2 py-1 w-full"}),
            "debit": forms.NumberInput(attrs={"step": "0.01", "min": "0", "class": "border rounded px-2 py-1 w-32 text-right debit"}),
            "credit": forms.NumberInput(attrs={"step": "0.01", "min": "0", "class": "border rounded px-2 py-1 w-32 text-right credit"}),
        }

    def clean_compte(self):
        c = (self.cleaned_data.get("compte") or "").strip()
        if not c.isdigit() or len(c) < 2:
            raise forms.ValidationError(gettext_lazy("Compte PCMN invalide (chiffres uniquement)."))
        return c.ljust(6, "0") if len(c) < 6 else c

    def clean(self):
        cleaned = super().clean()
        d, c = cleaned.get("debit") or ZERO, cleaned.get("credit") or ZERO
        if d and c:
            raise forms.ValidationError(gettext_lazy("Une ligne est soit au débit, soit au crédit."))
        return cleaned


class BaseLignesOD(forms.BaseInlineFormSet):
    def clean(self):
        super().clean()
        debit = credit = ZERO
        nb = 0
        for f in self.forms:
            if not getattr(f, "cleaned_data", None) or f.cleaned_data.get("DELETE"):
                continue
            debit += f.cleaned_data.get("debit") or ZERO
            credit += f.cleaned_data.get("credit") or ZERO
            nb += 1
        if nb < 2:
            raise forms.ValidationError(gettext_lazy("Une opération comporte au moins deux lignes."))
        if debit != credit:
            raise forms.ValidationError(gettext_lazy("L'opération n'est pas équilibrée : débit %(d)s € ≠ crédit %(c)s €.") % {"d": debit, "c": credit})


LignesODFormSet = forms.inlineformset_factory(OperationDiverse, LigneOperationDiverse, form=LigneODForm,
                                              formset=BaseLignesOD, extra=4, can_delete=True)


@never_cache
@login_required
def od_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    ods = OperationDiverse.objects.filter(societe=request.user.societe).prefetch_related("lignes")
    annee = request.GET.get("annee")
    if annee and annee.isdigit():
        ods = ods.filter(date__year=int(annee))
    return render(request, "compta/bilan/od_liste.html", {"ods": ods, "annee": annee or ""})


def _od_form(request, od=None):
    societe = request.user.societe
    instance = od or OperationDiverse(societe=societe)
    form = OperationDiverseForm(request.POST or None, instance=instance)
    formset = LignesODFormSet(request.POST or None, instance=instance, prefix="lignes")
    if request.method == "POST":
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                obj = form.save(commit=False)
                obj.societe = societe
                if not obj.cree_par_id:
                    obj.cree_par = request.user
                obj.save()
                formset.instance = obj
                formset.save()
            _log(request, f"Opération diverse – {obj.libelle}")
            messages.success(request, _("L'opération diverse a été enregistrée."))
            return redirect("compta:od_liste")
        messages.error(request, _("Le formulaire contient des erreurs."))
    return render(request, "compta/bilan/od_form.html", {
        "form": form, "formset": formset, "od": od, "comptes_pcmn": COMPTES_CONTREPARTIE,
    })


@never_cache
@login_required
def od_ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    return _od_form(request)


@never_cache
@login_required
def od_modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return _od_form(request, get_object_or_404(OperationDiverse, societe=request.user.societe, pk=pk))


@login_required
def od_supprimer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    od = get_object_or_404(OperationDiverse, societe=request.user.societe, pk=pk)
    if request.method == "POST":
        od.delete()
        messages.success(request, _("L'opération diverse a été supprimée."))
        return redirect("compta:od_liste")
    return render(request, "compta/immo/supprimer.html", {
        "titre": _("Supprimer l'opération diverse"), "objet": od, "retour": "compta:od_liste",
    })



# ==================================================================
# DERNIER BILAN (comptable) : saisie par rubriques
# ==================================================================
def _lignes_saisie(schema):
    return {cote: [(cle,) + libelle_rubrique(cle) for cle in cles] for cote, cles in SAISIE[schema].items()}


class BilanReferenceForm(forms.ModelForm):
    """Données générales + un champ montant par rubrique des deux schémas (le schéma choisi décide)."""

    class Meta:
        model = BilanReference
        fields = ["annee", "schema", "etabli_par", "date_depot", "remarques"]
        widgets = {
            "date_depot": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, societe=None, **kwargs):
        self.societe = societe
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.widget.attrs.setdefault("class", "border rounded px-3 py-2 w-full")
        cles = {c for sch in SAISIE.values() for cotes in sch.values() for c in cotes}
        for cle in sorted(cles):
            self.fields[f"m_{cle}"] = forms.DecimalField(
                required=False, max_digits=15, decimal_places=2,
                initial=self.instance.montants.get(cle) if self.instance.pk else None,
                widget=forms.NumberInput(attrs={"step": "0.01", "class": "montant border rounded px-2 py-1 w-40 text-right",
                                                "data-cle": cle}),
            )

    def lignes(self):
        """{schéma: {côté: [(cle, code, libellé, champ)]}} pour le template."""
        return {
            schema: {cote: [(cle, code, lib, self[f"m_{cle}"]) for cle, code, lib in lignes]
                     for cote, lignes in _lignes_saisie(schema).items()}
            for schema in SAISIE
        }

    def clean_annee(self):
        annee = self.cleaned_data["annee"]
        if annee < 1990 or annee > timezone.localdate().year:
            raise forms.ValidationError(gettext_lazy("Exercice invalide."))
        qs = BilanReference.objects.filter(societe=self.societe, annee=annee)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(gettext_lazy("Un bilan de référence existe déjà pour cet exercice."))
        return annee

    def clean(self):
        cleaned = super().clean()
        schema = cleaned.get("schema") or BilanReference.Schema.ABREGE
        montants = {}
        for cote, cles in SAISIE[schema].items():
            for cle in cles:
                v = cleaned.get(f"m_{cle}")
                if v:
                    montants[cle] = str(v)
        total = lambda cote: sum((Decimal(montants.get(c, "0")) for c in SAISIE[schema][cote]), ZERO)
        ecart = total("actif") - total("passif")
        if not montants:
            raise forms.ValidationError(gettext_lazy("Indiquez au moins un montant."))
        if abs(ecart) >= Decimal("0.01"):
            raise forms.ValidationError(
                gettext_lazy("Le bilan n'est pas équilibré : total actif – total passif = %(e)s €.") % {"e": ecart})
        self.montants = montants
        return cleaned

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.montants = self.montants
        if commit:
            obj.save()
        return obj


@never_cache
@login_required
def references_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    refs = BilanReference.objects.filter(societe=request.user.societe)
    return render(request, "compta/bilan/references_liste.html", {"refs": refs})


def _reference_form(request, ref=None):
    societe = request.user.societe
    instance = ref or BilanReference(societe=societe)
    form = BilanReferenceForm(request.POST or None, instance=instance, societe=societe)
    if request.method == "POST":
        if form.is_valid():
            obj = form.save(commit=False)
            obj.societe = societe
            if not obj.cree_par_id:
                obj.cree_par = request.user
            obj.save()
            _log(request, f"Bilan de référence {obj.annee}")
            messages.success(request, _("Le bilan %(annee)s a été enregistré. Il sert de base aux bilans suivants.") % {"annee": obj.annee})
            return redirect(f"{reverse('compta:bilan')}?annee={obj.annee}")
        messages.error(request, _("Le formulaire contient des erreurs."))
    return render(request, "compta/bilan/reference_form.html", {"form": form, "ref": ref})


@never_cache
@login_required
def reference_ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    return _reference_form(request)


@never_cache
@login_required
def reference_modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return _reference_form(request, get_object_or_404(BilanReference, societe=request.user.societe, pk=pk))


@login_required
def reference_supprimer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    ref = get_object_or_404(BilanReference, societe=request.user.societe, pk=pk)
    if request.method == "POST":
        ref.delete()
        messages.success(request, _("Le bilan de référence a été supprimé."))
        return redirect("compta:references_liste")
    return render(request, "compta/immo/supprimer.html", {
        "titre": _("Supprimer le bilan de référence"), "objet": ref, "retour": "compta:references_liste",
    })


# ==================================================================
# CRÉANCES CLIENTS (factures non payées par ancienneté + locations à facturer)
# ==================================================================
@never_cache
@login_required
def creances_clients(request):
    if not _autorise(request.user):
        return _refus(request)
    from .creances import creances_clients as calcul
    from .locations_a_facturer import a_facturer

    societe = request.user.societe
    creances = calcul(societe)
    locations = a_facturer(societe)
    total_locations = sum((l["montant_htva"] for l in locations), Decimal("0.00"))
    if request.GET.get("export") == "pdf":
        from .etats_pdf import creances_pdf
        return creances_pdf(request, creances, locations, total_locations,
                            sum((l["montant_tvac"] for l in locations), Decimal("0.00")))
    return render(request, "compta/creances_clients.html", {
        "c": creances,
        "locations": locations,
        "total_locations": total_locations,
        "total_locations_tvac": sum((l["montant_tvac"] for l in locations), Decimal("0.00")),
    })
