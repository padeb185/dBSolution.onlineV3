"""Documents PDF d'une location : contrat à signer, état des lieux départ / retour, reçu de caution."""
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.utils.translation import gettext as _

from core.pdf import montant, nom_fichier, reponse_pdf

from .views import _autorise, _queryset


def _personne(location):
    """Fiche du locataire portant les coordonnées (particulier, pilote ou société cliente)."""
    if location.societe_cliente_id:
        return location.societe_cliente
    return location.client_pilotage.client_particulier if location.client_pilotage_id else location.client


def _conducteurs(location):
    """Locataire (personne physique) et deuxième pilote ; une ligne vide à compléter pour une société."""
    personnes = [] if location.societe_cliente_id else [_personne(location)]
    if location.deuxieme_pilote:
        personnes.append(getattr(location.deuxieme_pilote, "client_particulier", None) or location.deuxieme_pilote)
    lignes = [{"nom": f"{p.prenom or ''} {p.nom or ''}".strip(), "naissance": p.date_naissance,
               "permis": p.numero_permis} for p in personnes if p]
    if location.societe_cliente_id or not lignes:
        lignes.insert(0, {})
    return lignes


def _postes(location):
    postes = [(location.libelle_facture, location.prix_vehicule_tvac)]
    postes += [(b.libelle, b.total_tvac) for b in location.boxes_liste]
    postes += [(o.libelle, o.total_tvac) for o in location.options_liste]
    if location.total_deuxieme_pilote_tvac:
        postes.append((location.libelle_deuxieme_pilote, location.total_deuxieme_pilote_tvac))
    if location.carburant_inclus:
        postes.append((location.libelle_carburant, location.total_carburant_tvac))
    if location.instructeur_id:
        postes.append((location.libelle_instructeur, location.total_instructeur_tvac))
    if location.total_km_supplementaires_tvac:
        postes.append((location.libelle_km_supplementaires, location.total_km_supplementaires_tvac))
    return postes


def _clauses(location):
    clauses = [
        _("Le véhicule est loué pour la période et l'utilisation indiquées ; il est restitué à la date et à l'heure "
          "prévues, dans l'état constaté au départ (voir l'état des lieux)."),
        _("Seuls les conducteurs mentionnés au contrat, titulaires d'un permis de conduire valable, peuvent conduire "
          "le véhicule. Il ne peut être ni sous-loué ni prêté."),
        _("Les amendes, péages et infractions pendant la période de location sont à charge du locataire."),
        _("Tout accident, dommage, perte ou vol est signalé immédiatement au loueur."),
    ]
    if location.a_caution:
        clauses.append(_("La caution est restituée après le contrôle du véhicule au retour et le paiement des sommes "
                         "dues ; les dommages constatés et les montants impayés peuvent en être retenus."))
    if location.prix_km_supplementaire:
        clauses.append(_("Les kilomètres parcourus au-delà du kilométrage prévu sont facturés au tarif indiqué."))
    if not location.carburant_inclus:
        clauses.append(_("Le véhicule est restitué avec le même niveau de carburant qu'au départ ; le carburant "
                         "manquant est facturé."))
    return clauses


def _elements(location):
    elements = [
        _("Pare-chocs avant"), _("Capot"), _("Pare-brise et vitres"), _("Côté gauche (aile, portes, bas de caisse)"),
        _("Côté droit (aile, portes, bas de caisse)"), _("Toit"), _("Coffre et pare-chocs arrière"),
        _("Rétroviseurs"), _("Feux et clignotants"), _("Jantes"), _("Pneus"), _("Sièges et habitacle"),
        _("Témoins du tableau de bord"), _("Documents de bord et clés"), _("Triangle, gilet, trousse de secours"),
    ]
    if location.type_location == "circuit":
        elements += [_("Freins (plaquettes, disques)"), _("Harnais et ceintures"), _("Extincteur"),
                     _("Anneau de remorquage"), _("Niveaux et fuites")]
    return elements


def _contrat(request, location):
    from facture.models import ConditionsGenerales
    cg = ConditionsGenerales.pour_societe(location.societe, ConditionsGenerales.Type.LOCATION)
    return "voiture_location/pdf_contrat.html", _("Contrat_de_location"), {
        "locataire": _personne(location), "conducteurs": _conducteurs(location), "postes": _postes(location),
        "clauses": _clauses(location), "conditions_generales": [cg] if cg else [],
    }


def _etat_lieux(request, location):
    from agenda.models import AgendaLocation
    return "voiture_location/pdf_etat_lieux.html", _("Etat_des_lieux"), {
        "suivi": getattr(location, "agenda_location", None), "niveaux": AgendaLocation.NiveauEssence.choices,
        "elements": _elements(location), "moments": [_("Départ"), _("Retour")],
    }


def _recu_caution(request, location):
    """Caution reçue (avant clôture) ou décompte de restitution (après clôture)."""
    if not location.a_caution or not location.caution_date:
        raise Http404
    cloturee = bool(location.caution_date_cloture)
    lignes = [
        (_("Location"), f"{location.lieu or location.get_type_location_display()} – "
                        f"{location.date_debut:%d/%m/%Y}"),
        (_("Caution reçue le"), f"{location.caution_date:%d/%m/%Y} ({location.get_caution_mode_display()})"),
        (_("Montant de la caution (€)"), montant(location.caution_montant)),
    ]
    if cloturee:
        lignes += [(_("Montant retenu sur la caution (€)"), montant(location.caution_retenue, "0")),
                   (_("Motif de la retenue"), location.caution_motif),
                   (_("Caution clôturée le"), f"{location.caution_date_cloture:%d/%m/%Y}"),
                   (_("Restitution par"), location.get_caution_mode_restitution_display()
                    if location.caution_restituee else "")]
    p = _personne(location)
    adresse = getattr(p, "adresse", None)
    return "core/pdf/recu.html", _("Decompte_de_caution") if cloturee else _("Recu_de_caution"), {
        "titre": _("Décompte et restitution de la caution") if cloturee else _("Reçu de caution"),
        "remboursement": cloturee, "lignes": [(libelle, v) for libelle, v in lignes if v],
        "montant_recu": location.caution_restituee if cloturee else Decimal(location.caution_montant),
        "tiers_nom": location.nom_locataire, "vehicule": location.voiture_exemplaire,
        "tiers_adresse": f"{adresse.rue} {adresse.numero}\n{adresse.code_postal} {adresse.ville}" if adresse else "",
        "note": "" if cloturee else _("La caution n'est pas un paiement de la location : elle est restituée après le "
                                      "contrôle du véhicule au retour et le paiement des sommes dues."),
    }


DOCUMENTS = {"contrat": _contrat, "etat-des-lieux": _etat_lieux, "caution": _recu_caution}


@login_required
def location_document_pdf(request, location_id, document):
    if not _autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    if document not in DOCUMENTS:
        raise Http404
    location = get_object_or_404(_queryset(request), id=location_id)
    template, nom, contexte = DOCUMENTS[document](request, location)
    ex = location.voiture_exemplaire
    return reponse_pdf(request, template, {
        "location": location, "ex": ex, "reference": f"LOC-{str(location.pk)[:8].upper()}", **contexte,
    }, nom_fichier(nom, ex.immatriculation or "", location.date_debut.isoformat()))
