"""Saisie des couples de serrage d'un moteur (motoriste + code moteur) : un tableau, une ligne par organe et étape."""
from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.forms import modelformset_factory
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .couples import defauts, lignes_du_moteur, organes_proposes
from .models import CoupleSerrage, MoteurVoiture

CHAMPS = ["organe", "precision", "etape", "couple", "unite", "angle_degres", "remarque", "source"]


class LigneForm(forms.ModelForm):
    class Meta:
        model = CoupleSerrage
        fields = CHAMPS
        widgets = {
            "couple": forms.NumberInput(attrs={"step": "0.1", "min": "0", "class": "w-24"}),
            "angle_degres": forms.NumberInput(attrs={"step": "1", "min": "0", "max": "720", "class": "w-20"}),
            "etape": forms.NumberInput(attrs={"min": "1", "max": "9", "class": "w-14"}),
        }

    def vide(self):
        cd = getattr(self, "cleaned_data", {}) or {}
        return cd.get("couple") is None and cd.get("angle_degres") is None


@never_cache
@login_required
def couples_du_moteur(request, moteur_id):
    moteur = get_object_or_404(MoteurVoiture, id=moteur_id)
    existantes = lignes_du_moteur(moteur)
    qs = CoupleSerrage.objects.filter(pk__in=[c.pk for c in existantes])
    deja = {c.organe for c in existantes}
    valeurs = defauts(moteur)
    # Lignes proposées : chaque organe pas encore saisi (bougies pré-remplies), puis 4 lignes libres
    initiales = [{"organe": o, "etape": 1, "unite": "NM", **valeurs.get(o, {})} for o in organes_proposes(moteur) if o not in deja]
    initiales += [{"organe": "AUTRE", "etape": 1, "unite": "NM"} for _ in range(4)]
    FormSet = modelformset_factory(CoupleSerrage, form=LigneForm, extra=len(initiales), can_delete=True)
    formset = FormSet(request.POST or None, queryset=qs.order_by("organe", "precision", "etape"), initial=initiales,
                      prefix="c")
    # Lignes proposées validées même sans modification (ex. bougies pré-remplies à 25 Nm)
    for f in formset.extra_forms:
        f.empty_permitted = False
    if request.method == "POST" and formset.is_valid():
        n = 0
        for f in formset.forms:
            supprimer = f.cleaned_data.get("DELETE") or f.vide()
            if f.instance.pk and supprimer:
                f.instance.delete()
                continue
            if supprimer:
                continue
            obj = f.save(commit=False)
            obj.motoriste, obj.code_moteur = moteur.motoriste, moteur.code_moteur
            obj.save()
            n += 1
        messages.success(request, _("Couples de serrage du moteur %(c)s enregistrés (%(n)s lignes).") % {"c": moteur.code_moteur, "n": n})
        return redirect("voiture_moteur:moteur_detail", moteur_id=moteur.id)
    # Ordre logique des lignes existantes (vilebrequin → guides de chaîne), puis les lignes proposées
    from .couples import ORDRE
    formes = sorted(formset.forms[:len(existantes)],
                    key=lambda f: (ORDRE.index(f.instance.organe) if f.instance.organe in ORDRE else 99,
                                   f.instance.precision, f.instance.etape)) + formset.forms[len(existantes):]
    return render(request, "voiture_moteur/couples_form.html", {"moteur": moteur, "formset": formset, "formes": formes})
