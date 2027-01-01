"""États PDF de la comptabilité : journal de caisse / banque, journal général, balance, créances clients."""
from decimal import Decimal

from django.utils.translation import gettext as _

from core.pdf import montant, nom_fichier, tableau_pdf

ZERO = Decimal("0.00")


def _jour(d):
    return d.strftime("%d/%m/%Y") if d else "—"


def _periode(annee, mois):
    return f"{mois:02d}/{annee}" if mois else str(annee)


def journal_compte_pdf(request, compte, lignes, annee, mois, report, solde_fin, numerote=False):
    """Journal de caisse ou de banque : report, mouvements, solde progressif ; signatures pour la caisse."""
    caisse = compte.type == compte.Type.CAISSE
    entrees = sum((l["entree"] for l in lignes), ZERO)
    sorties = sum((l["sortie"] for l in lignes), ZERO)

    def libelle(l):
        objet = l.get("objet")
        texte = str(l["libelle"])
        return f"{texte} ({_('extourné')})" if l.get("extourne") and objet.est_extourne else texte

    corps = [["", "", _("Report"), "", "", "", montant(report, "0")]]
    corps += [[_jour(l["date"]), l["piece"] or "", libelle(l), f"{l['contrepartie']} {l['intitule_contrepartie']}",
               montant(l["entree"]), montant(l["sortie"]), montant(l["solde"], "0")] for l in lignes]
    totaux = [[_("Total de la période"), "", "", "", montant(entrees, "0"), montant(sorties, "0"),
               montant(solde_fin, "0")]]
    colonnes = [(_("Date"), "g"), (_("Pièce"), "g"), (_("Libellé"), "g"), (_("Contrepartie"), "g"),
                (_("Entrée"), "d"), (_("Sortie"), "d"), (_("Solde"), "d")]
    if numerote:  # GoBD : numéro continu des écritures
        colonnes.insert(0, (_("N°"), "d"))
        for ligne, l in zip(corps, [None, *lignes]):
            ligne.insert(0, (l or {}).get("numero") or "")
        totaux[0].insert(0, "")
    details = [str(compte.nom), compte.banque, f"IBAN {compte.iban}" if compte.iban else "",
               f"{_('Compte')} {compte.compte_affiche}", f"{_('Période')} : {_periode(annee, mois)}"]
    return tableau_pdf(
        request, _("Journal de caisse") if caisse else _("Journal de banque"),
        [{"colonnes": colonnes, "lignes": corps, "totaux": totaux}],
        nom_fichier(_("Journal_de_caisse") if caisse else _("Journal_de_banque"), compte.nom, annee,
                    f"{mois:02d}" if mois else ""),
        sous_titre=" – ".join(d for d in details if d),
        kpis=[(_("Report (début de période)"), f"{montant(report, '0')} €"),
              (_("Entrées"), f"{montant(entrees, '0')} €"), (_("Sorties"), f"{montant(sorties, '0')} €"),
              (_("Solde fin de période"), f"{montant(solde_fin, '0')} €")],
        signatures=(_("Responsable de la caisse"), _("Contrôlé par")) if caisse else (),
    )


def _section_balance(bal, total_debit, total_credit, plan):
    return {
        "titre": _("Balance des comptes"),
        "colonnes": [(plan["code"] if plan else _("Compte"), "g"), (_("Intitulé"), "g"), (_("Débit"), "d"),
                     (_("Crédit"), "d"), (_("Solde débiteur"), "d"), (_("Solde créditeur"), "d")],
        "lignes": [[b["compte"], b["intitule"], montant(b["debit"]), montant(b["credit"]),
                    montant(max(b["solde"], ZERO)), montant(max(-b["solde"], ZERO))] for b in bal],
        "totaux": [[_("Total"), "", montant(total_debit, "0"), montant(total_credit, "0"),
                    montant(sum((max(b["solde"], ZERO) for b in bal), ZERO), "0"),
                    montant(sum((max(-b["solde"], ZERO) for b in bal), ZERO), "0")]],
    }


def journal_general_pdf(request, ecritures, bal, annee, mois, total_debit, total_credit, plan, compte="",
                        partiel=False, balance_seule=False):
    sections = []
    if not balance_seule:
        sections.append({
            "titre": _("Écritures"),
            "colonnes": [(_("Date"), "g"), (_("Journal"), "g"), (_("Pièce"), "g"),
                         (plan["code"] if plan else _("Compte"), "g"), (_("Intitulé du compte"), "g"),
                         (_("Libellé"), "g"), (_("Débit"), "d"), (_("Crédit"), "d")],
            "lignes": [[_jour(e["date"]), e["journal"], e["piece"], e["compte"], e["intitule"], e["libelle"],
                        montant(e["debit"]), montant(e["credit"])] for e in ecritures],
            "totaux": [[_("Total"), "", "", "", "", "", montant(total_debit, "0"), montant(total_credit, "0")]],
        })
    sections.append(_section_balance(bal, total_debit, total_credit, plan))
    titre = _("Balance des comptes") if balance_seule else _("Journal général (débit / crédit)")
    details = [f"{_('Période')} : {_periode(annee, mois)}"]
    if compte:
        details.append(f"{_('Compte (commence par)')} {compte}")
    if partiel:
        details.append(_("sources sélectionnées uniquement"))
    return tableau_pdf(
        request, titre, sections,
        nom_fichier(_("Balance") if balance_seule else _("Journal_general"), annee, f"{mois:02d}" if mois else ""),
        sous_titre=" – ".join(details), indicatif=True, paysage=not balance_seule,
        kpis=[(_("Total débit"), f"{montant(total_debit, '0')} €"),
              (_("Total crédit"), f"{montant(total_credit, '0')} €"),
              (_("Contrôle"), _("Équilibré") if abs(total_debit - total_credit) < Decimal("0.01")
               else _("Déséquilibré"))],
    )


def creances_pdf(request, c, locations, total_locations, total_locations_tvac):
    tranches = list(c["tranches"].items())
    factures = [l for client in c["clients"] for l in
                [dict(ligne, client=client["nom"]) for ligne in client["factures"]]]
    sections = [
        {"titre": _("Factures non payées par client et par ancienneté"),
         "colonnes": [(_("Client"), "g"), (_("Factures"), "d"), *[(lib, "d") for _k, lib in tranches],
                      (_("Total"), "d")],
         "lignes": [[cl["nom"], cl["nb"], *[montant(cl["tranches"][k]) for k, _l in tranches], montant(cl["total"])]
                    for cl in c["clients"]],
         "totaux": [[_("Total"), c["nb_factures"], *[montant(c["totaux"][k], "0") for k, _l in tranches],
                     montant(c["total"], "0")]],
         "vide": _("Aucune facture client en attente de paiement.")},
    ]
    if factures:
        sections.append({
            "titre": _("Détail des factures"),
            "colonnes": [(_("Client"), "g"), (_("Numéro"), "g"), (_("Date"), "g"), (_("Échéance"), "g"),
                         (_("Retard (jours)"), "d"), (_("Reste à payer"), "d")],
            "lignes": [[l["client"], l["facture"].numero, _jour(l["facture"].issue_date), _jour(l["echeance"]),
                        max(l["retard"], 0) or "", montant(l["reste"])] for l in factures]})
    if locations:
        sections.append({
            "titre": _("Locations réalisées pas encore facturées"),
            "colonnes": [(_("Fin de la location"), "g"), (_("Véhicule"), "g"), (_("Client"), "g"), (_("Lieu"), "g"),
                         (_("HTVA"), "d"), (_("TVAC"), "d")],
            "lignes": [[_jour(l["date"]), l["location"].voiture_exemplaire.immatriculation or "—",
                        l["location"].nom_locataire or "—", l["location"].lieu or "—", montant(l["montant_htva"]),
                        montant(l["montant_tvac"])] for l in locations],
            "totaux": [[_("Total"), "", "", "", montant(total_locations, "0"), montant(total_locations_tvac, "0")]]})
    return tableau_pdf(
        request, _("Créances clients"), sections, nom_fichier(_("Creances_clients"), c["aujourdhui"].isoformat()),
        sous_titre=_("Situation au %(jour)s") % {"jour": _jour(c["aujourdhui"])},
        kpis=[(_("Créances clients (TVAC)"), f"{montant(c['total'], '0')} €"),
              (_("Dont échues"), f"{montant(c['echu'], '0')} €"),
              (_("Locations à facturer (HTVA)"), f"{montant(total_locations, '0')} €")],
    )
