"""Documents PDF d'une vente de véhicule : bon de commande, check-list de l'état, reçu de paiement, liste."""
from decimal import Decimal

from django.http import Http404
from django.utils.translation import gettext as _

from core.pdf import montant, nom_fichier, reponse_pdf, tableau_pdf

from .checklist import rubriques_numerotees

ZERO = Decimal("0.00")
ACOMPTE_MAX_BE = Decimal("0.15")  # AR du 5 avril 2019, art. 4 : 15 % du prix, vente à un consommateur


def _contexte(request, vente):
    return {"vente": vente, "ex": vente.exemplaire, "belgique": vente.pays == "BE",
            "vendeur_email": getattr(request.user, "email_entreprise", "") or ""}


def _nom(titre, vente):
    return nom_fichier(titre, vente.numero, vente.exemplaire.immatriculation or "")


def bon_commande(request, vente):
    from .cgv import conditions_vente_pdf
    ctx = _contexte(request, vente)
    consommateur = vente.type_acheteur == vente.TypeAcheteur.PARTICULIER
    ctx.update({
        "moteur": vente.exemplaire.voiture_moteur,
        "acompte_max": (vente.prix_tvac * ACOMPTE_MAX_BE).quantize(ZERO) if ctx["belgique"] and consommateur else None,
        "documents": [
            (vente.doc_certificat_immatriculation, _("Certificat d'immatriculation")),
            (vente.doc_coc, _("Certificat de conformité (COC)")),
            (vente.doc_carnet_entretien, _("Carnet d'entretien / historique")),
            (vente.doc_car_pass, _("Car-Pass")),
            (vente.doc_controle_technique, _("Certificat de contrôle technique")),
        ],
        "conditions_generales": conditions_vente_pdf(vente.societe),
    })
    return reponse_pdf(request, "voiture_vente/pdf_bon_commande.html", ctx, _nom(_("Bon_de_commande"), vente))


def check_list(request, vente):
    return reponse_pdf(request, "voiture_vente/pdf_checklist.html",
                       {**_contexte(request, vente), "rubriques": rubriques_numerotees()},
                       _nom(_("Etat_du_vehicule"), vente))


def recu(request, vente):
    if not vente.numero or not vente.est_payee:
        raise Http404
    return reponse_pdf(request, "core/pdf/recu.html", {
        "titre": _("Reçu de paiement"), "montant_recu": vente.prix_tvac, "vehicule": vente.exemplaire,
        "tiers_nom": vente.acheteur_nom, "tiers_adresse": vente.acheteur_adresse,
        "lignes": [(_("Date du paiement"), f"{vente.date_paiement:%d/%m/%Y}"),
                   (_("Mode de paiement"), vente.get_mode_paiement_display()),
                   (_("Facture"), f"{vente.numero} – {vente.date_vente:%d/%m/%Y}"),
                   (_("Reste à payer"), f"{montant(0, '0')} €")],
        "note": (_("Vente annulée par la note de crédit %(nc)s du %(d)s.") % {
            "nc": vente.numero_note_credit, "d": f"{vente.date_annulation:%d/%m/%Y}"}) if vente.est_annulee else "",
    }, _nom(_("Recu"), vente))


DOCUMENTS_VENTE = {"bon-commande": bon_commande, "check-list": check_list, "recu": recu}


def liste_pdf(request, ventes, annee, statut):
    ventes = list(ventes)
    emises = [v for v in ventes if v.est_emise]
    htva, tva, tvac = (sum((getattr(v, c) for v in emises), ZERO) for c in ("prix_htva", "montant_tva", "prix_tvac"))
    return tableau_pdf(
        request, _("Ventes de véhicules"),
        [{"colonnes": [(_("N°"), "g"), (_("Date"), "g"), (_("Véhicule"), "g"), (_("Immatriculation"), "g"),
                       (_("Acheteur"), "g"), (_("Régime TVA"), "g"), (_("HTVA"), "d"), (_("Total"), "d"),
                       (_("Paiement"), "g"), (_("Statut"), "g")],
          "lignes": [[v.numero or "—", f"{v.date_vente:%d/%m/%Y}",
                      f"{v.exemplaire.voiture_marque} {v.exemplaire.voiture_modele.nom_modele}",
                      v.exemplaire.immatriculation or "—", v.acheteur_nom or "—", v.get_regime_tva_display(),
                      montant(v.prix_htva, "0"), montant(v.prix_tvac, "0"),
                      f"{v.date_paiement:%d/%m/%Y}" if v.date_paiement else _("À encaisser"), v.get_statut_display()]
                     for v in ventes],
          "totaux": [[_("Ventes émises"), "", "", "", "", "", montant(htva, "0"), montant(tvac, "0"), "", ""]],
          "vide": _("Aucune vente de véhicule.")}],
        nom_fichier(_("Ventes_de_vehicules"), annee),
        sous_titre=" – ".join(str(x) for x in (annee or _("Toutes les années"), statut) if x),
        kpis=[(_("Ventes émises"), len(emises)), (_("Total HTVA"), f"{montant(htva, '0')} €"),
              (_("TVA"), f"{montant(tva, '0')} €"), (_("Total TVAC"), f"{montant(tvac, '0')} €")],
    )
