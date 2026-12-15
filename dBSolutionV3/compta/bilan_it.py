"""
Bilancio d'esercizio italien (codice civile : stato patrimoniale art. 2424, conto economico art. 2425 ; bilancio in
forma abbreviata art. 2435-bis) établi à partir des rubriques internes (compta.bilan.comptes_annuels) : mêmes
montants, autre présentation (schémas du D.Lgs. 139/2015, sans area straordinaria).

    Stato patrimoniale : attivo B (immobilizzazioni I à III), C (attivo circolante I à IV), D (ratei e risconti) ;
                         passivo A (patrimonio netto I à IX), B (fondi per rischi e oneri), D (debiti), E (ratei e
                         risconti)
    Conto economico    : A (valore della produzione 1 à 5), B (costi della produzione 6 à 14), C (proventi e oneri
                         finanziari 16 et 17), risultato prima delle imposte, 20 imposte, 21 utile (perdita)

    COMPLET : schéma ordinaire (art. 2424 / 2425) avec les voci numérotées
    ABREGE  : forma abbreviata (art. 2435-bis) – stato patrimoniale limité aux lettres et chiffres romains,
              crediti et debiti avec la part exigible au-delà de l'exercice suivant ; conto economico sans le détail
              des voci 9 (personale)

Correspondances retenues (à valider par le commercialista) :
  • frais d'établissement → B.I.1 costi di impianto e di ampliamento ; mobilier, matériel roulant, location-
    financement et autres immobilisations corporelles → B.II.4 altri beni ;
  • créances à plus d'un an → C.II.5-quater verso altri, « esigibili oltre l'esercizio successivo » ;
  • réserves → A.IV/VI riserva legale e altre riserve ; subsides en capital → E ratei e risconti (risconti passivi) ;
  • dettes salariales et sociales → D.13 debiti verso istituti di previdenza (les salaires dus relèvent de D.14) ;
  • approvisionnements, variation des stocks de marchandises comprise → B.6 (la voce B.11 n'est pas isolée) ;
  • services → B.7, sauf leasing et locations (comptes 6124) → B.8 godimento di beni di terzi ;
  • amortissements et réductions de valeur → B.10 ; provisions pour risques → B.12 ;
  • produits et charges non récurrents → A.5 altri ricavi e proventi / B.14 oneri diversi di gestione ;
  • oneri sociali : comptes PCMN 621, 622 et 624, le reste des rémunérations en B.9.a salari e stipendi.

Imposte (stima, società di capitali, période de 12 mois, sans variazioni in aumento / in diminuzione) :
  • IRES 24 % (art. 77 TUIR ; IRES premiale à 20 % non appliquée) ;
  • IRAP 3,9 % (art. 16 D.Lgs. 446/1997, aliquota ordinaria ; les régions peuvent la majorer jusqu'à 0,92 point) sur
    le valore della produzione netta = A − B + B.9 + B.10.c-d + B.12 + B.13, moins la déduction intégrale du coût du
    personnel à durée indéterminée (art. 11 c. 4-octies) — hypothèse : tout le personnel est à durée indéterminée.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

IRES = Decimal("24")
IRAP = Decimal("3.9")

ONERI_SOCIALI = ("621", "622", "624")
GODIMENTO = ("6124",)


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _detail(ca, rubrique, prefixes):
    detail = ca.get("detail_resultat") or {}
    return sum((x.get("montant", ZERO) for c, x in detail.items()
                if x.get("rubrique") == rubrique and str(c).startswith(prefixes)), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    oneri = _detail(ca, "remunerations", ONERI_SOCIALI)
    godimento = _detail(ca, "services", GODIMENTO)
    x = {
        # ---- Attivo
        "impianto": _s(A, "frais_etablissement"),
        "altre_immateriali": _s(A, "immo_incorporelles"),
        "terreni": _s(A, "terrains_constructions"),
        "impianti": _s(A, "installations"),
        "altri_beni": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "in_corso": _s(A, "en_cours"),
        "finanziarie": _s(A, "immo_financieres"),
        "rimanenze": _s(A, "stocks"),
        "clienti": _s(A, "creances_commerciales"),
        "altri_crediti": _s(A, "autres_creances", "creances_plus_un_an"),
        "crediti_oltre": _s(A, "creances_plus_un_an"),
        "attivita_fin": _s(A, "placements"),
        "liquide": _s(A, "disponible"),
        "ratei_attivi": _s(A, "regul_actif"),
        # ---- Passivo
        "capitale": _s(P, "capital"),
        "rivalutazione": _s(P, "plus_values_reevaluation"),
        "riserve": _s(P, "reserves"),
        "a_nuovo": _s(P, "resultat_reporte"),
        "utile": _s(P, "resultat_exercice"),
        "fondi": _s(P, "provisions"),
        "banche_entro": _s(P, "dettes_echeant", "dettes_financieres"),
        "banche_oltre": _s(P, "dettes_plus_un_an"),
        "acconti": _s(P, "acomptes_recus"),
        "fornitori": _s(P, "dettes_commerciales"),
        "tributari": _s(P, "dettes_impots"),
        "previdenza": _s(P, "dettes_remunerations"),
        "altri_debiti": _s(P, "autres_dettes"),
        "ratei_passivi": _s(P, "regul_passif", "subsides"),
        # ---- Conto economico (charges positives, soustraites dans les totaux)
        "ricavi": _s(R, "chiffre_affaires"),
        "variazioni": _s(R, "variation_en_cours"),
        "incrementi": _s(R, "production_immobilisee"),
        "altri_ricavi": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "materie": _s(R, "approvisionnements"),
        "servizi": _s(R, "services") - godimento,
        "godimento": godimento,
        "salari": _s(R, "remunerations") - oneri,
        "oneri_sociali": oneri,
        "ammortamenti": _s(R, "amortissements"),
        "svalutazioni": _s(R, "reductions_valeur"),
        "accantonamenti": _s(R, "provisions_rc"),
        "oneri_diversi": _s(R, "autres_charges_exploitation", "charges_non_recurrentes_exploitation"),
        "proventi_fin": _s(R, "produits_financiers"),
        "oneri_fin": _s(R, "charges_financieres"),
        "imposte": _s(R, "impots"),
        "altre_imposte": _s(R, "autres_resultat"),
        "risultato": TR["exercice"],
    }
    x["immateriali"] = x["impianto"] + x["altre_immateriali"]
    x["materiali"] = x["terreni"] + x["impianti"] + x["altri_beni"] + x["in_corso"]
    x["immobilizzazioni"] = x["immateriali"] + x["materiali"] + x["finanziarie"]
    x["crediti"] = x["clienti"] + x["altri_crediti"]
    x["circolante"] = x["rimanenze"] + x["crediti"] + x["attivita_fin"] + x["liquide"]
    x["totale_attivo"] = x["immobilizzazioni"] + x["circolante"] + x["ratei_attivi"]
    x["patrimonio"] = x["capitale"] + x["rivalutazione"] + x["riserve"] + x["a_nuovo"] + x["utile"]
    x["banche"] = x["banche_entro"] + x["banche_oltre"]
    x["debiti"] = x["banche"] + x["acconti"] + x["fornitori"] + x["tributari"] + x["previdenza"] + x["altri_debiti"]
    x["debiti_oltre"] = x["banche_oltre"]
    x["totale_passivo"] = x["patrimonio"] + x["fondi"] + x["debiti"] + x["ratei_passivi"]
    x["valore_produzione"] = x["ricavi"] + x["variazioni"] + x["incrementi"] + x["altri_ricavi"]
    x["personale"] = x["salari"] + x["oneri_sociali"]
    x["amm_svalutazioni"] = x["ammortamenti"] + x["svalutazioni"]
    x["costi_produzione"] = (x["materie"] + x["servizi"] + x["godimento"] + x["personale"] + x["amm_svalutazioni"]
                             + x["accantonamenti"] + x["oneri_diversi"])
    x["differenza"] = x["valore_produzione"] - x["costi_produzione"]
    x["finanziari"] = x["proventi_fin"] - x["oneri_fin"]
    x["ante_imposte"] = x["differenza"] + x["finanziari"]
    x["dopo_imposte"] = x["ante_imposte"] - x["imposte"]
    return x


def presentation_it(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : stato patrimoniale (attivo, passivo) et conto economico."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    attivo = [L("B)", "Immobilizzazioni", "immobilizzazioni", 0, True),
              L("I.", "Immobilizzazioni immateriali", "immateriali", 1)]
    if complet:
        attivo += [L("1)", "Costi di impianto e di ampliamento", "impianto"),
                   L("7)", "Altre", "altre_immateriali")]
    attivo += [L("II.", "Immobilizzazioni materiali", "materiali", 1)]
    if complet:
        attivo += [L("1)", "Terreni e fabbricati", "terreni"),
                   L("2)", "Impianti e macchinario", "impianti"),
                   L("4)", "Altri beni", "altri_beni"),
                   L("5)", "Immobilizzazioni in corso e acconti", "in_corso")]
    attivo += [L("III.", "Immobilizzazioni finanziarie", "finanziarie", 1),
               L("C)", "Attivo circolante", "circolante", 0, True),
               L("I.", "Rimanenze", "rimanenze", 1),
               L("II.", "Crediti", "crediti", 1)]
    if complet:
        attivo += [L("1)", "Verso clienti", "clienti"),
                   L("5-quater)", "Verso altri", "altri_crediti")]
    attivo += [L("", "di cui esigibili oltre l'esercizio successivo", "crediti_oltre", 3),
               L("III.", "Attività finanziarie che non costituiscono immobilizzazioni", "attivita_fin", 1),
               L("IV.", "Disponibilità liquide", "liquide", 1),
               L("D)", "Ratei e risconti", "ratei_attivi", 0, True),
               L("", "Totale attivo", "totale_attivo", 0, True)]

    passivo = [L("A)", "Patrimonio netto", "patrimonio", 0, True),
               L("I.", "Capitale", "capitale", 1),
               L("III.", "Riserve di rivalutazione", "rivalutazione", 1),
               L("IV–VI.", "Riserva legale e altre riserve", "riserve", 1),
               L("VIII.", "Utili (perdite) portati a nuovo", "a_nuovo", 1),
               L("IX.", "Utile (perdita) dell'esercizio", "utile", 1),
               L("B)", "Fondi per rischi e oneri", "fondi", 0, True),
               L("D)", "Debiti", "debiti", 0, True)]
    if complet:
        passivo += [L("4)", "Debiti verso banche", "banche", 1),
                    L("", "di cui esigibili oltre l'esercizio successivo", "banche_oltre", 3),
                    L("6)", "Acconti", "acconti", 1),
                    L("7)", "Debiti verso fornitori", "fornitori", 1),
                    L("12)", "Debiti tributari", "tributari", 1),
                    L("13)", "Debiti verso istituti di previdenza e di sicurezza sociale", "previdenza", 1),
                    L("14)", "Altri debiti", "altri_debiti", 1)]
    else:
        passivo += [L("", "di cui esigibili oltre l'esercizio successivo", "debiti_oltre", 3)]
    passivo += [L("E)", "Ratei e risconti", "ratei_passivi", 0, True),
                L("", "Totale passivo", "totale_passivo", 0, True)]

    ce = [L("A)", "Valore della produzione", "valore_produzione", 0, True),
          L("1)", "Ricavi delle vendite e delle prestazioni", "ricavi", 1),
          L("2)", "Variazioni delle rimanenze di prodotti in corso di lavorazione, semilavorati e finiti", "variazioni", 1),
          L("4)", "Incrementi di immobilizzazioni per lavori interni", "incrementi", 1),
          L("5)", "Altri ricavi e proventi", "altri_ricavi", 1),
          L("B)", "Costi della produzione", "costi_produzione", 0, True),
          L("6)", "Per materie prime, sussidiarie, di consumo e di merci", "materie", 1),
          L("7)", "Per servizi", "servizi", 1),
          L("8)", "Per godimento di beni di terzi", "godimento", 1),
          L("9)", "Per il personale", "personale", 1, complet)]
    if complet:
        ce += [L("a)", "Salari e stipendi", "salari"),
               L("b)", "Oneri sociali", "oneri_sociali")]
    ce += [L("10)", "Ammortamenti e svalutazioni", "amm_svalutazioni", 1)]
    if complet:
        ce += [L("a–b)", "Ammortamento delle immobilizzazioni", "ammortamenti"),
               L("d)", "Svalutazione dei crediti e delle disponibilità liquide", "svalutazioni")]
    ce += [L("12)", "Accantonamenti per rischi", "accantonamenti", 1),
           L("14)", "Oneri diversi di gestione", "oneri_diversi", 1),
           L("", "Differenza tra valore e costi della produzione (A − B)", "differenza", 0, True),
           L("C)", "Proventi e oneri finanziari", "finanziari", 0, True),
           L("16)", "Altri proventi finanziari", "proventi_fin", 1),
           L("17)", "Interessi e altri oneri finanziari", "oneri_fin", 1),
           L("", "Risultato prima delle imposte (A − B ± C)", "ante_imposte", 0, True),
           L("20)", "Imposte sul reddito dell'esercizio, correnti, differite e anticipate", "imposte", 1),
           L("21)", "Utile (perdita) dell'esercizio", "dopo_imposte", 0, True)]
    if n["altre_imposte"] or n1["altre_imposte"]:
        ce += [L("", "Altre imposte e rettifiche (rubrique interne « autres résultats »)", "altre_imposte", 1),
               L("", "Risultato dell'esercizio (contabilità)", "risultato", 0, True)]
    return attivo, passivo, ce


# Voce du conto economico (art. 2425) pour le détail par conto : (ordre, code, libellé)
CE_RUBRIQUE = {
    "chiffre_affaires": (1, "A.1", "Ricavi delle vendite e delle prestazioni"),
    "variation_en_cours": (2, "A.2", "Variazioni delle rimanenze di prodotti"),
    "production_immobilisee": (3, "A.4", "Incrementi di immobilizzazioni per lavori interni"),
    "autres_produits_exploitation": (4, "A.5", "Altri ricavi e proventi"),
    "produits_non_recurrents_exploitation": (4, "A.5", "Altri ricavi e proventi"),
    "approvisionnements": (5, "B.6", "Per materie prime, sussidiarie, di consumo e di merci"),
    "services": (6, "B.7–8", "Per servizi e per godimento di beni di terzi"),
    "remunerations": (7, "B.9", "Per il personale"),
    "amortissements": (8, "B.10", "Ammortamenti e svalutazioni"),
    "reductions_valeur": (8, "B.10", "Ammortamenti e svalutazioni"),
    "provisions_rc": (9, "B.12", "Accantonamenti per rischi"),
    "autres_charges_exploitation": (10, "B.14", "Oneri diversi di gestione"),
    "charges_non_recurrentes_exploitation": (10, "B.14", "Oneri diversi di gestione"),
    "produits_financiers": (11, "C.16", "Altri proventi finanziari"),
    "charges_financieres": (12, "C.17", "Interessi e altri oneri finanziari"),
    "impots": (13, "20", "Imposte sul reddito dell'esercizio"),
    "autres_resultat": (14, "", "Altre imposte e rettifiche"),
}


def detail_resultat_it(ca, cb, pays="IT"):
    """Détail du conto economico par conto du piano dei conti, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = CE_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne(g["code"], g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre in (1, 2, 3, 4, 11),
        })
    return groupes


def impots_it(ca, aliquota_irap=IRAP):
    """IRES et IRAP estimées (société de capitaux)."""
    x = _postes(ca)
    base_ires = max(x["ante_imposte"], ZERO)
    ires = (base_ires * IRES / 100).quantize(Q2)
    rettifiche = x["personale"] + x["svalutazioni"] + x["accantonamenti"]
    deduzione = x["personale"]
    base_irap = max(x["differenza"] + rettifiche - deduzione, ZERO)
    irap = (base_irap * Decimal(aliquota_irap) / 100).quantize(Q2)
    totale = ires + irap
    return {
        "ante_imposte": x["ante_imposte"], "base_ires": base_ires, "ires": ires, "aliquota_ires": IRES,
        "differenza": x["differenza"], "rettifiche": rettifiche, "deduzione": deduzione,
        "base_irap": base_irap, "irap": irap, "aliquota_irap": Decimal(aliquota_irap),
        "totale": totale, "taux_effectif": (totale / base_ires * 100).quantize(Q2) if base_ires else ZERO,
        "comptabilise": x["imposte"],
    }
