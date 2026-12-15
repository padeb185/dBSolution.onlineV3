"""
Χρηματοοικονομικές καταστάσεις grecques (ν. 4308/2014, Ελληνικά Λογιστικά Πρότυπα, παράρτημα Β) établies à partir
des rubriques internes (compta.bilan.comptes_annuels) : mêmes montants, autre présentation.

    Ισολογισμός (υπόδειγμα Β.1.1, présentation par catégorie) : μη κυκλοφορούντα et κυκλοφορούντα περιουσιακά
              στοιχεία, καθαρή θέση, προβλέψεις, μακροπρόθεσμες et βραχυπρόθεσμες υποχρεώσεις
    Κατάσταση αποτελεσμάτων κατά είδος (υπόδειγμα Β.2.2)

    COMPLET : modèles Β.1.1 et Β.2.2
    ABREGE  : présentation συνοπτική (proche des modèles Β.5 / Β.6 des πολύ μικρές οντότητες) : regroupements seuls

Les modèles grecs n'ont pas de numérotation officielle des postes : la colonne « Codes » reste vide.

Correspondances retenues (à valider par le λογιστής) :
  • frais d'établissement → άυλα πάγια ; mobilier, matériel roulant, location-financement, autres → λοιπός εξοπλισμός ;
  • créances à plus d'un an → λοιπά μη κυκλοφορούντα χρηματοοικονομικά στοιχεία ;
  • subsides en capital → κρατικές επιχορηγήσεις (μακροπρόθεσμες υποχρεώσεις) ;
  • résultat reporté et résultat de l'exercice → αποτελέσματα εις νέο ;
  • services, provisions pour risques et autres charges d'exploitation → λοιπά έξοδα και ζημιές ;
  • approvisionnements (variation des stocks de marchandises comprise) → αγορές εμπορευμάτων και υλικών.

Φόρος εισοδήματος νομικών προσώπων (estimation) : 22 % du résultat avant impôts (art. 58 ν. 4172/2013 ; Deloitte et
PwC, « Greece – corporate taxes », 2026), sans ajustements fiscaux ni report de pertes ; προκαταβολή de 80 % de
l'impôt de l'exercice due avec l'impôt (art. 71 ν. 4172/2013). Τέλος επιτηδεύματος des personnes morales : supprimé
en 2026 hors Attique, réduit de 50 % en Attique en 2027, aboli en 2028 (ν. 5355/2026) — non calculé.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

TAUX_IS = Decimal("22")
PROKATAVOLI = Decimal("80")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    x = {
        "akinita": _s(A, "terrains_constructions"),
        "michanologikos": _s(A, "installations"),
        "loipos_exoplismos": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "aula": _s(A, "frais_etablissement", "immo_incorporelles"),
        "ypo_kataskevi": _s(A, "en_cours"),
        "xrim_mi_kykl": _s(A, "immo_financieres", "creances_plus_un_an"),
        "apothemata": _s(A, "stocks"),
        "emporikes_apait": _s(A, "creances_commerciales"),
        "loipes_apait": _s(A, "autres_creances"),
        "loipa_xrim": _s(A, "placements"),
        "propliromena": _s(A, "regul_actif"),
        "tameiaka": _s(A, "disponible"),
        "kefalaio": _s(P, "capital"),
        "anaprosarmogis": _s(P, "plus_values_reevaluation"),
        "apothematika": _s(P, "reserves"),
        "eis_neo": _s(P, "resultat_reporte", "resultat_exercice"),
        "provlepseis": _s(P, "provisions"),
        "daneia_makro": _s(P, "dettes_plus_un_an"),
        "epichorigiseis": _s(P, "subsides"),
        "trapezika": _s(P, "dettes_echeant", "dettes_financieres"),
        "emporikes_ypox": _s(P, "dettes_commerciales"),
        "foroi": _s(P, "dettes_impots"),
        "asfalistikoi": _s(P, "dettes_remunerations"),
        "loipes_ypox": _s(P, "autres_dettes", "acomptes_recus"),
        "dedouleumena": _s(P, "regul_passif"),
        "kyklos": _s(R, "chiffre_affaires"),
        "metavoles": _s(R, "variation_en_cours"),
        "idiopragogi": _s(R, "production_immobilisee"),
        "agores": _s(R, "approvisionnements"),
        "paroches": _s(R, "remunerations"),
        "aposveseis": _s(R, "amortissements"),
        "loipa_exoda": _s(R, "services", "provisions_rc", "autres_charges_exploitation",
                          "charges_non_recurrentes_exploitation"),
        "apomeioseis": _s(R, "reductions_valeur"),
        "loipa_esoda": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "pistotikoi": _s(R, "produits_financiers"),
        "xreostikoi": _s(R, "charges_financieres"),
        "foroi_eisodimatos": _s(R, "impots"),
        "loipoi_foroi": _s(R, "autres_resultat"),
        "apotelesma": TR["exercice"],
    }
    x["ensomata"] = x["akinita"] + x["michanologikos"] + x["loipos_exoplismos"]
    x["mi_kykloforounta"] = x["ensomata"] + x["aula"] + x["ypo_kataskevi"] + x["xrim_mi_kykl"]
    x["xrim_kykl"] = x["emporikes_apait"] + x["loipes_apait"] + x["loipa_xrim"] + x["propliromena"] + x["tameiaka"]
    x["kykloforounta"] = x["apothemata"] + x["xrim_kykl"]
    x["synolo_energ"] = x["mi_kykloforounta"] + x["kykloforounta"]
    x["kathari_thesi"] = x["kefalaio"] + x["anaprosarmogis"] + x["apothematika"] + x["eis_neo"]
    x["makroprothesmes"] = x["daneia_makro"] + x["epichorigiseis"]
    x["vraxyprothesmes"] = (x["trapezika"] + x["emporikes_ypox"] + x["foroi"] + x["asfalistikoi"] + x["loipes_ypox"]
                            + x["dedouleumena"])
    x["ypoxreoseis"] = x["makroprothesmes"] + x["vraxyprothesmes"]
    x["synolo_pathitiko"] = x["kathari_thesi"] + x["provlepseis"] + x["ypoxreoseis"]
    x["pro_tokon"] = (x["kyklos"] + x["metavoles"] + x["idiopragogi"] - x["agores"] - x["paroches"] - x["aposveseis"]
                      - x["loipa_exoda"] - x["apomeioseis"] + x["loipa_esoda"])
    x["pro_foron"] = x["pro_tokon"] + x["pistotikoi"] - x["xreostikoi"]
    x["meta_foron"] = x["pro_foron"] - x["foroi_eisodimatos"]
    return x


def presentation_gr(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : ισολογισμός (ενεργητικό, καθαρή θέση και υποχρεώσεις) et κατάσταση αποτελεσμάτων."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda lib, k, niveau=2, gras=False: _ligne("", lib, n[k], n1[k], niveau, gras)  # noqa: E731
    M = lambda lib, k, niveau=1, gras=False: _ligne("", lib, -n[k], -n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    actif = [L("Μη κυκλοφορούντα περιουσιακά στοιχεία", "mi_kykloforounta", 0, True),
             L("Ενσώματα πάγια", "ensomata", 1, complet)]
    if complet:
        actif += [L("Ακίνητα", "akinita"), L("Μηχανολογικός εξοπλισμός", "michanologikos"),
                  L("Λοιπός εξοπλισμός", "loipos_exoplismos")]
    actif += [L("Άυλα πάγια στοιχεία", "aula", 1),
              L("Προκαταβολές και μη κυκλοφορούντα στοιχεία υπό κατασκευή", "ypo_kataskevi", 1),
              L("Χρηματοοικονομικά στοιχεία", "xrim_mi_kykl", 1),
              L("Κυκλοφορούντα περιουσιακά στοιχεία", "kykloforounta", 0, True),
              L("Αποθέματα", "apothemata", 1),
              L("Χρηματοοικονομικά στοιχεία και προκαταβολές", "xrim_kykl", 1, complet)]
    if complet:
        actif += [L("Εμπορικές απαιτήσεις", "emporikes_apait"), L("Λοιπές απαιτήσεις", "loipes_apait"),
                  L("Λοιπά χρηματοοικονομικά στοιχεία", "loipa_xrim"), L("Προπληρωμένα έξοδα", "propliromena"),
                  L("Ταμειακά διαθέσιμα και ισοδύναμα", "tameiaka")]
    actif += [L("Σύνολο ενεργητικού", "synolo_energ", 0, True)]

    passif = [L("Καθαρή θέση", "kathari_thesi", 0, True)]
    if complet:
        passif += [L("Κεφάλαιο", "kefalaio", 1), L("Διαφορές αναπροσαρμογής", "anaprosarmogis", 1),
                   L("Αποθεματικά νόμων ή καταστατικού", "apothematika", 1),
                   L("Αποτελέσματα εις νέο", "eis_neo", 1)]
    passif += [L("Προβλέψεις", "provlepseis", 0, True),
               L("Υποχρεώσεις", "ypoxreoseis", 0, True),
               L("Μακροπρόθεσμες υποχρεώσεις", "makroprothesmes", 1, complet)]
    if complet:
        passif += [L("Δάνεια", "daneia_makro"), L("Κρατικές επιχορηγήσεις", "epichorigiseis")]
    passif += [L("Βραχυπρόθεσμες υποχρεώσεις", "vraxyprothesmes", 1, complet)]
    if complet:
        passif += [L("Τραπεζικά δάνεια", "trapezika"), L("Εμπορικές υποχρεώσεις", "emporikes_ypox"),
                   L("Φόρος εισοδήματος, λοιποί φόροι και τέλη", "foroi"),
                   L("Οργανισμοί κοινωνικής ασφάλισης", "asfalistikoi"),
                   L("Λοιπές υποχρεώσεις", "loipes_ypox"),
                   L("Έξοδα χρήσεως δουλευμένα και έσοδα επόμενων χρήσεων", "dedouleumena")]
    passif += [L("Σύνολο καθαρής θέσης, προβλέψεων και υποχρεώσεων", "synolo_pathitiko", 0, True)]

    ka = [L("Κύκλος εργασιών (καθαρός)", "kyklos", 1),
          L("Μεταβολές αποθεμάτων προϊόντων και παραγωγής σε εξέλιξη", "metavoles", 1),
          L("Ιδιοπαραγωγή παγίων", "idiopragogi", 1),
          M("Αγορές εμπορευμάτων και υλικών (μεταβολή αποθεμάτων εμπορευμάτων περιλαμβάνεται)", "agores"),
          M("Παροχές σε εργαζόμενους", "paroches"),
          M("Αποσβέσεις", "aposveseis"),
          M("Λοιπά έξοδα και ζημιές", "loipa_exoda"),
          M("Απομειώσεις περιουσιακών στοιχείων", "apomeioseis"),
          L("Λοιπά έσοδα και κέρδη", "loipa_esoda", 1),
          L("Αποτελέσματα προ τόκων και φόρων", "pro_tokon", 0, True),
          L("Πιστωτικοί τόκοι και συναφή έσοδα", "pistotikoi", 1),
          M("Χρεωστικοί τόκοι και συναφή έξοδα", "xreostikoi"),
          L("Αποτέλεσμα προ φόρων", "pro_foron", 0, True),
          M("Φόροι εισοδήματος", "foroi_eisodimatos"),
          L("Αποτέλεσμα περιόδου μετά από φόρους", "meta_foron", 0, True)]
    if n["loipoi_foroi"] or n1["loipoi_foroi"]:
        ka += [M("Λοιποί φόροι και προσαρμογές (rubrique interne « autres résultats »)", "loipoi_foroi"),
               L("Αποτέλεσμα περιόδου (λογιστική)", "apotelesma", 0, True)]
    return actif, passif, ka


KA_RUBRIQUE = {
    "chiffre_affaires": (1, "Κύκλος εργασιών (καθαρός)"),
    "variation_en_cours": (2, "Μεταβολές αποθεμάτων προϊόντων και παραγωγής σε εξέλιξη"),
    "production_immobilisee": (3, "Ιδιοπαραγωγή παγίων"),
    "approvisionnements": (4, "Αγορές εμπορευμάτων και υλικών"),
    "remunerations": (5, "Παροχές σε εργαζόμενους"),
    "amortissements": (6, "Αποσβέσεις"),
    "services": (7, "Λοιπά έξοδα και ζημιές"),
    "provisions_rc": (7, "Λοιπά έξοδα και ζημιές"),
    "autres_charges_exploitation": (7, "Λοιπά έξοδα και ζημιές"),
    "charges_non_recurrentes_exploitation": (7, "Λοιπά έξοδα και ζημιές"),
    "reductions_valeur": (8, "Απομειώσεις περιουσιακών στοιχείων"),
    "autres_produits_exploitation": (9, "Λοιπά έσοδα και κέρδη"),
    "produits_non_recurrents_exploitation": (9, "Λοιπά έσοδα και κέρδη"),
    "produits_financiers": (11, "Πιστωτικοί τόκοι και συναφή έσοδα"),
    "charges_financieres": (12, "Χρεωστικοί τόκοι και συναφή έξοδα"),
    "impots": (13, "Φόροι εισοδήματος"),
    "autres_resultat": (14, "Λοιποί φόροι και προσαρμογές"),
}


def detail_resultat_gr(ca, cb, pays="GR"):
    """Détail de la κατάσταση αποτελεσμάτων par compte ΕΓΛΣ, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, libelle = KA_RUBRIQUE.get(x["rubrique"], (99, x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne("", g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre in (1, 2, 3, 9, 11),
        })
    return groupes


def impots_gr(ca):
    x = _postes(ca)
    base = max(x["pro_foron"], ZERO)
    impot = (base * TAUX_IS / 100).quantize(Q2)
    return {
        "pro_foron": x["pro_foron"], "base": base, "impot": impot, "taux": TAUX_IS,
        "prokatavoli": (impot * PROKATAVOLI / 100).quantize(Q2), "taux_prokatavoli": PROKATAVOLI,
        "comptabilise": x["foroi_eisodimatos"],
    }
