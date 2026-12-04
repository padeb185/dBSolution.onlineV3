"""
Caution d'une location (circuit ou route) et dommages constatés au retour.

  - réception : caisse (espèces) ou banque → 488000 Cautionnements reçus ;
  - dommages : liste des réparations (pièces + main-d'œuvre TVAC), puis facture de dommages ;
  - clôture : restitution du solde (caisse / banque) et retenue imputée sur la facture de dommages
    (paiement « Retenue sur la caution » : 488000 → 400000).
"""
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from .forms import CautionClotureForm, CautionReceptionForm, DommageLocationForm
from .views import _autorise, _log, _peut_facturer, _queryset

ACTION_CAUTION_RECUE = gettext_noop("Caution reçue")
ACTION_CAUTION_CLOTUREE = gettext_noop("Caution clôturée")
ACTION_CAUTION_ROUVERTE = gettext_noop("Caution rouverte")
ACTION_DOMMAGE = gettext_noop("Dommage de location")
ACTION_FACTURE_DOMMAGES = gettext_noop("Facture des dommages de location")


def _retour(location):
    return redirect("voiture_location:location_caution", location_id=location.pk)


def _erreurs(form):
    return " ".join(str(e) for erreurs in form.errors.values() for e in erreurs)


@never_cache
@login_required
def location_caution(request, location_id):
    if not _autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    location = get_object_or_404(_queryset(request), id=location_id)
    from facture.services import facturer_dommages, synchroniser_retenue_caution

    form_reception = CautionReceptionForm(instance=location, prefix="rec")
    form_cloture = CautionClotureForm(instance=location, prefix="clo", initial={
        "caution_retenue": location.caution_retenue or location.retenue_proposee,
        "caution_date_cloture": location.caution_date_cloture or timezone.localdate(),
        "caution_mode_restitution": location.caution_mode_restitution if location.caution_date_cloture
        else location.caution_mode,
    })
    form_dommage = DommageLocationForm(prefix="dom", initial={"date_constat": location.date_fin or timezone.localdate()})

    if request.method == "POST":
        action = request.POST.get("action")
        try:
            with transaction.atomic():
                if action == "reception":
                    if location.caution_date_cloture:
                        raise ValueError(_("La caution est clôturée : rouvrez-la avant de la modifier."))
                    form_reception = CautionReceptionForm(request.POST, instance=location, prefix="rec")
                    if not form_reception.is_valid():
                        raise ValueError(_erreurs(form_reception))
                    form_reception.save()
                    _log(request.user, ACTION_CAUTION_RECUE, location)
                    messages.success(request, _("Caution enregistrée."))

                elif action == "dommage":
                    form_dommage = DommageLocationForm(request.POST, request.FILES, prefix="dom")
                    if not form_dommage.is_valid():
                        raise ValueError(_erreurs(form_dommage))
                    dommage = form_dommage.save(commit=False)
                    dommage.location = location
                    dommage.save()
                    _log(request.user, ACTION_DOMMAGE, location)
                    messages.success(request, _("Dommage ajouté : %(montant)s € TVAC.") % {"montant": f"{dommage.total_tvac:.2f}"})

                elif action == "supprimer_dommage":
                    dommage = get_object_or_404(location.dommages, pk=request.POST.get("dommage_id"))
                    dommage.delete()
                    messages.success(request, _("Dommage supprimé."))

                elif action == "cloturer":
                    if not location.a_caution or not location.caution_date:
                        raise ValueError(_("Enregistrez d'abord la réception de la caution."))
                    form_cloture = CautionClotureForm(request.POST, instance=location, prefix="clo")
                    if not form_cloture.is_valid():
                        raise ValueError(_erreurs(form_cloture))
                    location = form_cloture.save()
                    non_imputee = synchroniser_retenue_caution(location)
                    _log(request.user, ACTION_CAUTION_CLOTUREE, location)
                    if location.caution_restituee:
                        messages.success(request, _("Caution clôturée : %(rendu)s € à restituer au client (%(mode)s).")
                                         % {"rendu": f"{location.caution_restituee:.2f}",
                                            "mode": location.get_caution_mode_restitution_display()})
                    else:
                        messages.success(request, _("Caution clôturée : entièrement retenue."))
                    if non_imputee:
                        messages.warning(request, _(
                            "%(montant)s € de la retenue ne sont imputés sur aucune facture de dommages émise : "
                            "facturez les dommages puis émettez la facture (la retenue y sera reprise automatiquement)."
                        ) % {"montant": f"{non_imputee:.2f}"})

                elif action == "rouvrir":
                    location.caution_date_cloture = None
                    location.caution_retenue = Decimal("0")
                    location.save(update_fields=["caution_date_cloture", "caution_retenue", "updated_at"])
                    synchroniser_retenue_caution(location)
                    _log(request.user, ACTION_CAUTION_ROUVERTE, location)
                    messages.info(request, _("Caution rouverte : la restitution et la retenue sont annulées."))

                elif action == "facturer":
                    if not _peut_facturer(request.user):
                        raise ValueError(_("Accès refusé"))
                    if request.POST.get("tva_present"):
                        location.dommages_soumis_tva = request.POST.get("dommages_soumis_tva") == "1"
                        location.save(update_fields=["dommages_soumis_tva", "updated_at"])
                    facture, creee, solde = facturer_dommages(location, request.user)
                    if facture is None:
                        if solde < 0:
                            messages.warning(request, _(
                                "Les dommages déjà facturés dépassent le nouveau total (%(montant)s € TVAC) : "
                                "établissez une note de crédit.") % {"montant": f"{-solde:.2f}"})
                        else:
                            messages.info(request, _("Les dommages sont déjà entièrement facturés."))
                        return _retour(location)
                    _log(request.user, ACTION_FACTURE_DOMMAGES, location)
                    messages.success(request, _("Facture des dommages (brouillon) : %(montant)s € TVAC. "
                                                "Vérifiez-la puis émettez-la.") % {"montant": f"{solde:.2f}"})
                    return redirect("facture:modifier", pk=facture.pk)
                else:
                    raise ValueError(_("Action inconnue."))
        except ValueError as e:
            messages.error(request, str(e))
            location.refresh_from_db()
        except Exception as e:  # validation du modèle (plafond espèces, dates…)
            from django.core.exceptions import ValidationError
            if not isinstance(e, ValidationError):
                raise
            messages.error(request, " ".join(e.messages))
            location.refresh_from_db()
        else:
            return _retour(location)

    return render(request, "voiture_location/location_caution.html", {
        "location": location,
        "form_reception": form_reception,
        "form_cloture": form_cloture,
        "form_dommage": form_dommage,
        "peut_facturer": _peut_facturer(request.user),
        "factures_dommages": location.factures_dommages,
        "paiements_caution": [p for f in location.factures_dommages for p in f.paiements.all() if p.mode == "CAUTION"],
    })
