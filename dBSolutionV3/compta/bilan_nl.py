"""
Jaarrekening néerlandaise (Burgerlijk Wetboek, boek 2, titel 9 ; Besluit modellen jaarrekening)
établie à partir des rubriques internes (compta.bilan.comptes_annuels) : mêmes montants, autre présentation.

    Balans : art. 2:364 à 2:376 BW (vaste activa, vlottende activa, eigen vermogen, voorzieningen,
             langlopende et kortlopende schulden)
    Winst-en-verliesrekening : indeling par nature (categoriale indeling, art. 2:377 lid 3 BW, postes a à o)

    COMPLET : tous les postes des articles cités
    ABREGE  : kleine rechtspersoon – postes principaux du bilan ; les postes 2:377 lid 3 a à d et g sont
              regroupés en « bruto-bedrijfsresultaat » (art. 2:397 lid 3, applicable aux petites sociétés)

La colonne « Codes » donne l'article du boek 2 BW (balans) ou la lettre de l'art. 2:377 lid 3 (W&V).

Correspondances retenues (à valider par le boekhouder / accountant) :
  • frais d'établissement → immateriële vaste activa ;
  • créances à plus d'un an → overige vorderingen (à mentionner dans la toelichting) ;
  • comptes de régularisation d'actif → overlopende activa (sous les vorderingen, art. 2:370 lid 1 d) ;
  • subsides en capital et comptes de régularisation de passif → overlopende passiva ;
  • dettes fiscales, salariales et sociales → belastingen en premies sociale verzekeringen ;
  • résultat reporté et résultat de l'exercice → onverdeelde winst ;
  • sociale lasten : comptes PCMN 621, 622 et 624 (pensioenlasten : 624), le reste des rémunérations en lonen.
Vennootschapsbelasting : estimation 2026 (19 % jusqu'à 200 000 €, 25,8 % au-delà ; source : Belastingdienst,
« Veranderingen vennootschapsbelasting 2026 »), sans aftrekposten, verliesverrekening ni innovatiebox.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")

# Vennootschapsbelasting 2026 (Belastingdienst)
VPB_TAUX_BAS = Decimal("19")
VPB_TAUX_HAUT = Decimal("25.8")
VPB_SEUIL = Decimal("200000")

# Rémunérations (rubrique « remunerations ») classées en sociale lasten (PCMN) ; 624 = pensions
SOCIALE_LASTEN = ("621", "622", "624")
PENSIOENLASTEN = ("624",)


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _remunerations(ca, prefixes):
    """Part des rémunérations (détail par compte PCMN) dont le compte commence par l'un des préfixes."""
    detail = ca.get("detail_resultat") or {}
    return sum((x.get("montant", ZERO) for c, x in detail.items()
                if x.get("rubrique") == "remunerations" and str(c).startswith(prefixes)), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    sociale = _remunerations(ca, SOCIALE_LASTEN)
    x = {
        # ---- Activa
        "immaterieel": _s(A, "frais_etablissement", "immo_incorporelles"),
        "gebouwen": _s(A, "terrains_constructions"),
        "machines": _s(A, "installations"),
        "andere_vaste": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "in_uitvoering": _s(A, "en_cours"),
        "financieel": _s(A, "immo_financieres"),
        "voorraden": _s(A, "stocks"),
        "handelsdebiteuren": _s(A, "creances_commerciales"),
        "overige_vorderingen": _s(A, "autres_creances", "creances_plus_un_an"),
        "vorderingen_lang": _s(A, "creances_plus_un_an"),
        "overlopende_activa": _s(A, "regul_actif"),
        "effecten": _s(A, "placements"),
        "liquide": _s(A, "disponible"),
        # ---- Passiva
        "kapitaal": _s(P, "capital"),
        "herwaardering": _s(P, "plus_values_reevaluation"),
        "overige_reserves": _s(P, "reserves"),
        "onverdeelde_winst": _s(P, "resultat_reporte", "resultat_exercice"),
        "voorzieningen": _s(P, "provisions"),
        "langlopend": _s(P, "dettes_plus_un_an"),
        "kredietinstellingen": _s(P, "dettes_echeant", "dettes_financieres"),
        "vooruitbetalingen": _s(P, "acomptes_recus"),
        "leveranciers": _s(P, "dettes_commerciales"),
        "belastingen_premies": _s(P, "dettes_impots", "dettes_remunerations"),
        "overige_schulden": _s(P, "autres_dettes"),
        "overlopende_passiva": _s(P, "regul_passif", "subsides"),
        # ---- Winst-en-verliesrekening (art. 2:377 lid 3)
        "omzet": _s(R, "chiffre_affaires"),
        "wijziging_voorraden": _s(R, "variation_en_cours"),
        "geactiveerd": _s(R, "production_immobilisee"),
        "overige_opbrengsten": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "grondstoffen": _s(R, "approvisionnements"),
        "externe_kosten": _s(R, "services"),
        "lonen": _s(R, "remunerations") - sociale,
        "sociale_lasten": sociale,
        "pensioenlasten": _remunerations(ca, PENSIOENLASTEN),
        "afschrijvingen": _s(R, "amortissements"),
        "waardevermindering_vlottend": _s(R, "reductions_valeur"),
        "overige_kosten": _s(R, "provisions_rc", "autres_charges_exploitation",
                             "charges_non_recurrentes_exploitation"),
        "rentebaten": _s(R, "produits_financiers"),
        "rentelasten": _s(R, "charges_financieres"),
        "belastingen": _s(R, "impots"),
        "overige_mutaties": _s(R, "autres_resultat"),
        "resultaat": TR["exercice"],
    }
    x["materieel"] = x["gebouwen"] + x["machines"] + x["andere_vaste"] + x["in_uitvoering"]
    x["vaste_activa"] = x["immaterieel"] + x["materieel"] + x["financieel"]
    x["vorderingen"] = x["handelsdebiteuren"] + x["overige_vorderingen"] + x["overlopende_activa"]
    x["vlottende_activa"] = x["voorraden"] + x["vorderingen"] + x["effecten"] + x["liquide"]
    x["totaal_activa"] = x["vaste_activa"] + x["vlottende_activa"]
    x["eigen_vermogen"] = x["kapitaal"] + x["herwaardering"] + x["overige_reserves"] + x["onverdeelde_winst"]
    x["kortlopend"] = (x["kredietinstellingen"] + x["vooruitbetalingen"] + x["leveranciers"]
                       + x["belastingen_premies"] + x["overige_schulden"] + x["overlopende_passiva"])
    x["totaal_passiva"] = x["eigen_vermogen"] + x["voorzieningen"] + x["langlopend"] + x["kortlopend"]
    x["kosten_grond_extern"] = x["grondstoffen"] + x["externe_kosten"]
    x["bedrijfsopbrengsten"] = x["omzet"] + x["wijziging_voorraden"] + x["geactiveerd"] + x["overige_opbrengsten"]
    x["bruto_bedrijfsresultaat"] = x["bedrijfsopbrengsten"] - x["kosten_grond_extern"]
    x["personeel"] = x["lonen"] + x["sociale_lasten"]
    x["bedrijfslasten"] = (x["kosten_grond_extern"] + x["personeel"] + x["afschrijvingen"]
                           + x["waardevermindering_vlottend"] + x["overige_kosten"])
    x["bedrijfsresultaat"] = x["bedrijfsopbrengsten"] - x["bedrijfslasten"]
    x["financieel_resultaat"] = x["rentebaten"] - x["rentelasten"]
    x["voor_belastingen"] = x["bedrijfsresultaat"] + x["financieel_resultaat"]
    x["na_belastingen"] = x["voor_belastingen"] - x["belastingen"]
    return x


def presentation_nl(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : balans (activa, passiva) et winst-en-verliesrekening (categoriaal)."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    activa = [L("", "Vaste activa", "vaste_activa", 0, True),
              L("2:365", "Immateriële vaste activa", "immaterieel", 1),
              L("2:366", "Materiële vaste activa", "materieel", 1, complet)]
    if complet:
        activa += [L("", "Bedrijfsgebouwen en -terreinen", "gebouwen"),
                   L("", "Machines en installaties", "machines"),
                   L("", "Andere vaste bedrijfsmiddelen", "andere_vaste"),
                   L("", "Vaste bedrijfsmiddelen in uitvoering en vooruitbetalingen", "in_uitvoering")]
    activa += [L("2:367", "Financiële vaste activa", "financieel", 1),
               L("", "Vlottende activa", "vlottende_activa", 0, True),
               L("2:369", "Voorraden", "voorraden", 1),
               L("2:370", "Vorderingen", "vorderingen", 1, complet)]
    if complet:
        activa += [L("", "Vorderingen op handelsdebiteuren", "handelsdebiteuren"),
                   L("", "Overige vorderingen", "overige_vorderingen"),
                   L("", "waarvan met een looptijd langer dan een jaar", "vorderingen_lang", 3),
                   L("", "Overlopende activa", "overlopende_activa")]
    activa += [L("2:371", "Effecten", "effecten", 1),
               L("2:372", "Liquide middelen", "liquide", 1),
               L("", "Totaal activa", "totaal_activa", 0, True)]

    passiva = [L("2:373", "Eigen vermogen", "eigen_vermogen", 0, True)]
    if complet:
        passiva += [L("", "Geplaatst kapitaal", "kapitaal", 1),
                    L("", "Herwaarderingsreserve", "herwaardering", 1),
                    L("", "Overige reserves", "overige_reserves", 1),
                    L("", "Onverdeelde winst", "onverdeelde_winst", 1)]
    passiva += [L("2:374", "Voorzieningen", "voorzieningen", 0),
                L("2:375", "Langlopende schulden", "langlopend", 0),
                L("2:375", "Kortlopende schulden", "kortlopend", 0, True)]
    if complet:
        passiva += [L("", "Schulden aan kredietinstellingen", "kredietinstellingen", 1),
                    L("", "Ontvangen vooruitbetalingen op bestellingen", "vooruitbetalingen", 1),
                    L("", "Schulden aan leveranciers en handelskredieten", "leveranciers", 1),
                    L("", "Belastingen en premies sociale verzekeringen", "belastingen_premies", 1),
                    L("", "Overige schulden", "overige_schulden", 1),
                    L("", "Overlopende passiva", "overlopende_passiva", 1)]
    passiva += [L("", "Totaal passiva", "totaal_passiva", 0, True)]

    if complet:
        wv = [L("a", "Netto-omzet", "omzet", 1),
              L("b", "Wijziging in voorraden gereed product en onderhanden werk", "wijziging_voorraden", 1),
              L("c", "Geactiveerde productie voor het eigen bedrijf", "geactiveerd", 1),
              L("d", "Overige bedrijfsopbrengsten", "overige_opbrengsten", 1),
              L("", "Som der bedrijfsopbrengsten", "bedrijfsopbrengsten", 0, True),
              L("g", "Kosten van grond- en hulpstoffen en overige externe kosten", "kosten_grond_extern", 1),
              L("", "waarvan kosten van grond- en hulpstoffen (inkoopwaarde van de omzet)", "grondstoffen", 3),
              L("", "waarvan overige externe kosten", "externe_kosten", 3)]
    else:
        wv = [L("a–d, g", "Bruto-bedrijfsresultaat (art. 2:397 lid 3 BW)", "bruto_bedrijfsresultaat", 0, True)]
    wv += [L("e", "Lonen", "lonen", 1),
           L("f", "Sociale lasten", "sociale_lasten", 1),
           L("", "waarvan pensioenlasten", "pensioenlasten", 3),
           L("h", "Afschrijvingen op immateriële en materiële vaste activa", "afschrijvingen", 1),
           L("i", "Bijzondere waardevermindering van vlottende activa", "waardevermindering_vlottend", 1),
           L("j", "Overige bedrijfskosten", "overige_kosten", 1)]
    if complet:
        wv += [L("", "Som der bedrijfslasten", "bedrijfslasten", 0, True)]
    wv += [L("", "Bedrijfsresultaat", "bedrijfsresultaat", 0, True),
           L("m", "Rentebaten en soortgelijke opbrengsten", "rentebaten", 1),
           L("o", "Rentelasten en soortgelijke kosten", "rentelasten", 1),
           L("", "Financiële baten en lasten", "financieel_resultaat", 0, True),
           L("", "Resultaat voor belastingen", "voor_belastingen", 0, True),
           L("2:377", "Belastingen", "belastingen", 1),
           L("", "Resultaat na belastingen", "na_belastingen", 0, True),
           L("", "Overige mutaties (latente belastingen, fiscale reserves)", "overige_mutaties", 1),
           L("", "Resultaat boekjaar", "resultaat", 0, True)]
    return activa, passiva, wv


# Poste de la W&V (art. 2:377 lid 3) pour le détail par grootboekrekening : (ordre, code, libellé)
WV_RUBRIQUE = {
    "chiffre_affaires": (1, "a", "Netto-omzet"),
    "variation_en_cours": (2, "b", "Wijziging in voorraden gereed product en onderhanden werk"),
    "production_immobilisee": (3, "c", "Geactiveerde productie voor het eigen bedrijf"),
    "autres_produits_exploitation": (4, "d", "Overige bedrijfsopbrengsten"),
    "produits_non_recurrents_exploitation": (4, "d", "Overige bedrijfsopbrengsten"),
    "approvisionnements": (5, "g", "Kosten van grond- en hulpstoffen en overige externe kosten"),
    "services": (5, "g", "Kosten van grond- en hulpstoffen en overige externe kosten"),
    "remunerations": (6, "e–f", "Lonen en sociale lasten"),
    "amortissements": (8, "h", "Afschrijvingen op immateriële en materiële vaste activa"),
    "reductions_valeur": (9, "i", "Bijzondere waardevermindering van vlottende activa"),
    "provisions_rc": (10, "j", "Overige bedrijfskosten"),
    "autres_charges_exploitation": (10, "j", "Overige bedrijfskosten"),
    "charges_non_recurrentes_exploitation": (10, "j", "Overige bedrijfskosten"),
    "produits_financiers": (11, "m", "Rentebaten en soortgelijke opbrengsten"),
    "charges_financieres": (12, "o", "Rentelasten en soortgelijke kosten"),
    "impots": (13, "", "Belastingen"),
    "autres_resultat": (14, "", "Overige mutaties"),
}


def detail_resultat_nl(ca, cb, pays="NL"):
    """Détail de la winst-en-verliesrekening par grootboekrekening (grootboekschema NL), exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = WV_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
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


def vennootschapsbelasting(winst):
    """Vennootschapsbelasting estimée (2026) : 19 % jusqu'à 200 000 €, 25,8 % au-delà. (impôt, part à 19 %, part à 25,8 %)"""
    b = Decimal(winst or 0)
    if b <= 0:
        return ZERO, ZERO, ZERO
    bas = min(b, VPB_SEUIL) * VPB_TAUX_BAS / 100
    haut = max(b - VPB_SEUIL, ZERO) * VPB_TAUX_HAUT / 100
    q = Decimal("0.01")
    return (bas + haut).quantize(q), bas.quantize(q), haut.quantize(q)


def impots_nl(ca):
    x = _postes(ca)
    base = max(x["voor_belastingen"], ZERO)
    vpb, bas, haut = vennootschapsbelasting(base)
    return {
        "voor_belastingen": x["voor_belastingen"], "vpb": vpb, "vpb_bas": bas, "vpb_haut": haut,
        "taux_effectif": (vpb / base * 100).quantize(Decimal("0.01")) if base else ZERO,
        "comptabilise": x["belastingen"],
        "taux_bas": VPB_TAUX_BAS, "taux_haut": VPB_TAUX_HAUT, "seuil": VPB_SEUIL,
    }
