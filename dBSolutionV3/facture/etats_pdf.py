"""États PDF de la facturation : liste des factures émises, factures à payer, caisse et banque, reçu de paiement."""
from datetime import date
from decimal import Decimal

from django.utils.translation import gettext as _

from core.pdf import montant, nom_fichier, reponse_pdf, tableau_pdf

ZERO = Decimal("0.00")


def _jour(d):
    return d.strftime("%d/%m/%Y") if d else "—"


def _periode(annee, mois):
    return f"{mois:02d}/{annee}" if mois else str(annee)


def lire_periode(request, defaut):
    """(année, mois) demandés ; mois = 0 pour toute l'année."""
    def entier(cle, valeur, bornes):
        try:
            n = int(request.GET.get(cle) or valeur)
        except ValueError:
            return valeur
        return n if bornes[0] <= n <= bornes[1] else valeur
    return entier("annee", defaut.year, (1900, 9998)), entier("mois", 0, (0, 12))


def liste_factures_pdf(request, factures, ventes):
    """Factures et notes émises de la période (notes de crédit en négatif, factures internes exclues)."""
    from django.utils import timezone

    from .models import Facture
    annee, mois = lire_periode(request, timezone.localdate())

    def dans(jour):
        return bool(jour) and jour.year == annee and (not mois or jour.month == mois)

    lignes = []
    qs = factures.filter(statut=Facture.Statut.EMISE, client_est_societe=False, issue_date__year=annee)
    if mois:
        qs = qs.filter(issue_date__month=mois)
    for f in qs:
        type_ = str(f.libelle_type)
        if f.est_note:
            type_ = f"{f.libelle_document} – {type_}"
        lignes.append((f.issue_date, f.numero or "", type_, f.client_nom or f.nom_client_courant() or "—",
                       f.signe * Decimal(f.total_ht or 0), f.signe * Decimal(f.total_tva or 0),
                       f.signe * Decimal(f.total or 0),
                       "—" if f.est_note_credit else f.get_statut_paiement_display()))
    for v in ventes:
        if v.est_brouillon:
            continue
        type_ = str(_("Vente de véhicule"))
        if dans(v.date_vente):
            lignes.append((v.date_vente, v.numero or "", type_, v.acheteur_nom or "—", v.prix_htva, v.montant_tva,
                           v.prix_tvac, _("Payée") if v.est_payee else _("À encaisser")))
        if v.est_annulee and dans(v.date_annulation):
            lignes.append((v.date_annulation, v.numero_note_credit or "", f"{_('Note de crédit')} – {type_}",
                           v.acheteur_nom or "—", -v.prix_htva, -v.montant_tva, -v.prix_tvac, "—"))
    lignes.sort(key=lambda l: (l[0], l[1]))
    ht, tva, ttc = (sum((l[i] for l in lignes), ZERO) for i in (4, 5, 6))
    return tableau_pdf(
        request, _("Liste des factures"),
        [{"colonnes": [(_("Date"), "g"), (_("Numéro"), "g"), (_("Type"), "g"), (_("Client"), "g"),
                       (_("Total HTVA"), "d"), (_("TVA"), "d"), (_("Total TVAC"), "d"), (_("Paiement"), "g")],
          "lignes": [[_jour(l[0]), *l[1:4], montant(l[4], "0"), montant(l[5]), montant(l[6], "0"), l[7]]
                     for l in lignes],
          "totaux": [[_("Total"), "", "", "", montant(ht, "0"), montant(tva, "0"), montant(ttc, "0"), ""]],
          "vide": _("Aucune facture sur la période.")}],
        nom_fichier(_("Factures"), annee, f"{mois:02d}" if mois else ""),
        sous_titre=f"{_('Période')} : {_periode(annee, mois)}",
        kpis=[(_("Documents"), len(lignes)), (_("Total HTVA"), f"{montant(ht, '0')} €"),
              (_("TVA"), f"{montant(tva, '0')} €"), (_("Total TVAC"), f"{montant(ttc, '0')} €")],
        note=_("Factures et notes émises ; les notes de crédit sont déduites. Brouillons et factures internes exclus."),
    )


def a_payer_pdf(request, lignes, tranches, total, jour):
    def signe(achat, champ_signe, champ):
        return getattr(achat, champ_signe if getattr(achat, "est_note", False) else champ)
    return tableau_pdf(
        request, _("Factures à payer"),
        [{"colonnes": [(_("Date de la facture"), "g"), (_("Type"), "g"), (_("Fournisseur"), "g"),
                       (_("Référence facture"), "g"), (_("Libellé"), "g"), (_("HTVA"), "d"), (_("TVA"), "d"),
                       (_("À payer"), "d"), (_("Ancienneté (jours)"), "d")],
          "lignes": [[_jour(l["achat"].date_facture), l["nature"], getattr(l["achat"].fournisseur, "nom", "") or "—",
                      l["achat"].reference_facture or "—", l["libelle"] or "—",
                      montant(signe(l["achat"], "montant_htva_signe", "montant_htva_total")),
                      montant(signe(l["achat"], "montant_tva_signe", "montant_tva")),
                      montant(l["a_payer"], "0"), l["age"]] for l in lignes],
          "totaux": [[_("Total"), "", "", "", "", "", "", montant(total, "0"), ""]],
          "vide": _("Aucune facture d'achat à payer.")}],
        nom_fichier(_("Factures_a_payer"), jour.isoformat()),
        sous_titre=_("Situation au %(jour)s") % {"jour": _jour(jour)},
        kpis=[(_("Total à payer"), f"{montant(total, '0')} €")]
             + [(t["libelle"], f"{montant(t['total'], '0')} €") for t in tranches],
    )


def caisse_banque_pdf(request, journal, annee, mois, total_caisse, total_banque):
    lignes, debit, credit = [], ZERO, ZERO
    for e in journal:
        p = e["paiement"]
        piece = (p.facture.numero if p.facture else "") or getattr(p, "piece", "") or _("Acompte location")
        for l in e["lignes"]:
            debit += l["debit"]
            credit += l["credit"]
            lignes.append([_jour(p.date), e["journal"], piece, f"{l['compte']} {l['intitule']}", l["libelle"],
                           p.get_mode_display(), montant(l["debit"]), montant(l["credit"])])
    return tableau_pdf(
        request, _("Caisse et banque"),
        [{"titre": _("Journal des encaissements"),
          "colonnes": [(_("Date"), "g"), (_("Journal"), "g"), (_("Pièce"), "g"), (_("Compte"), "g"),
                       (_("Libellé"), "g"), (_("Mode de paiement"), "g"), (_("Débit"), "d"), (_("Crédit"), "d")],
          "lignes": lignes,
          "totaux": [[_("Total"), "", "", "", "", "", montant(debit, "0"), montant(credit, "0")]],
          "vide": _("Aucun encaissement sur la période.")}],
        nom_fichier(_("Caisse_et_banque"), annee, f"{mois:02d}" if mois else ""),
        sous_titre=f"{_('Période')} : {_periode(annee, mois)}",
        kpis=[(_("Encaissements caisse"), f"{montant(total_caisse, '0')} €"),
              (_("Encaissements banque"), f"{montant(total_banque, '0')} €"),
              (_("Total encaissé"), f"{montant(total_caisse + total_banque, '0')} €")],
    )


def recu_paiement_pdf(request, paiement):
    """Reçu d'un paiement de facture (ou d'un remboursement sur note de crédit)."""
    f = paiement.facture
    remboursement = paiement.montant < 0
    titre = _("Reçu de remboursement") if remboursement else _("Reçu de paiement")
    lignes = [
        (_("Date du paiement"), _jour(paiement.date)),
        (_("Mode de paiement"), paiement.get_mode_display()),
        (_("Référence"), paiement.reference),
        (f.libelle_document, f"{f.numero} – {_jour(f.issue_date)}"),
        (_("Total TVAC"), f"{montant(f.total, '0')} €"),
    ]
    if not remboursement:
        if f.total_notes_credit:
            lignes.append((_("Notes de crédit"), f"− {montant(f.total_notes_credit)} €"))
        lignes += [(_("Total déjà payé"), f"{montant(f.montant_paye, '0')} €"),
                   (_("Reste à payer"), f"{montant(f.reste_a_payer, '0')} €")]
    return reponse_pdf(request, "core/pdf/recu.html", {
        "titre": titre, "remboursement": remboursement, "montant_recu": abs(paiement.montant),
        "tiers_nom": f.client_nom or f.nom_client_courant(), "tiers_adresse": f.client_adresse,
        "lignes": [(l, v) for l, v in lignes if v], "vehicule": f.voiture_exemplaire,
    }, nom_fichier(_("Recu"), f.numero, date.isoformat(paiement.date)))
