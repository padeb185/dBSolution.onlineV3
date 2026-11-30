"""
Import d'un extrait bancaire (CODA, CAMT.053, CSV) dans un compte de trésorerie.

1. Envoi du fichier → lecture des mouvements (compta/import_banque.py) → aperçu.
2. Aperçu : chaque mouvement est coché ou non, avec sa contrepartie (PCMN) ;
   les entrées peuvent être rapprochées d'une facture client (compte bancaire par défaut).
3. Validation :
   - rapproché d'une facture → paiement de la facture (virement), qui apparaît dans le journal du compte ;
   - sinon → mouvement de trésorerie (avec la référence bancaire, la contrepartie et son IBAN).
Un mouvement déjà importé (même référence bancaire) n'est jamais repris ; un mouvement de même montant
déjà présent à ± 3 jours (encodé à la main, salaire, facture…) est signalé et décoché par défaut.
"""
from datetime import date, timedelta
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .import_banque import ErreurImport, facture_proposee, lire_extrait
from .models import MouvementTresorerie
from .plans_comptables import compte_interne, compte_national, plan_du_pays
from .views import _affichage_compte, _autorise, _comptes, _contexte_commun, _log, _pays, _refus

CLE_SESSION = "import_banque_%s"
MARGE_JOURS = 3


def _factures_ouvertes(societe):
    try:
        from facture.models import Facture
    except Exception:
        return []
    qs = (Facture.objects.filter(societe=societe, statut=Facture.Statut.EMISE)
          .exclude(statut_paiement=Facture.StatutPaiement.PAYE).order_by("-issue_date")[:500])
    return [f for f in qs if not f.est_note_credit and f.reste_a_payer > 0]


def _deja_importees(compte, references):
    refs = set(MouvementTresorerie.objects.filter(compte=compte, reference_import__in=references)
               .values_list("reference_import", flat=True))
    try:
        from facture.models import PaiementFacture
        refs |= set(PaiementFacture.objects.filter(facture__societe=compte.societe, reference__in=references)
                    .values_list("reference", flat=True))
    except Exception:
        pass
    return refs


def _preparer(compte, lignes):
    """Ajoute à chaque ligne : statut (nouveau / doublon probable / déjà importé), facture proposée, contrepartie."""
    refs = _deja_importees(compte, [l["reference"] for l in lignes])
    existantes = []
    if lignes:
        d0 = min(l["date"] for l in lignes) - timedelta(days=MARGE_JOURS)
        d1 = max(l["date"] for l in lignes) + timedelta(days=MARGE_JOURS)
        existantes = [(e["date"], e["entree"] - e["sortie"]) for e in compte.lignes(debut=d0, fin=d1)]
    factures = _factures_ouvertes(compte.societe) if compte.par_defaut else []
    prises = set()
    for l in lignes:
        l["deja"] = l["reference"] in refs
        l["doublon"] = (not l["deja"]) and any(
            m == l["montant"] and abs((d - l["date"]).days) <= MARGE_JOURS for d, m in existantes)
        f = facture_proposee(l, [x for x in factures if x.pk not in prises]) if not l["deja"] else None
        l["facture_id"] = str(f.pk) if f else ""
        if f:
            prises.add(f.pk)
        l["contrepartie"] = "400000" if f else "499000"
        l["importer"] = not l["deja"] and not l["doublon"]
    return lignes, factures


def _serialiser(lignes):
    return [{**l, "date": l["date"].isoformat(), "montant": str(l["montant"])} for l in lignes]


def _deserialiser(lignes):
    return [{**l, "date": date.fromisoformat(l["date"]), "montant": Decimal(l["montant"])} for l in lignes]


@never_cache
@login_required
def compte_importer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    compte = get_object_or_404(_comptes(request), pk=pk)
    pays = _pays(request)
    _affichage_compte(compte, pays)
    cle = CLE_SESSION % compte.pk
    contexte = {"compte": compte, **_contexte_commun(pays)}

    # --- 1. Lecture du fichier ---
    if request.method == "POST" and request.FILES.get("fichier"):
        fichier = request.FILES["fichier"]
        if fichier.size > 10 * 1024 * 1024:
            messages.error(request, _("Fichier trop volumineux (10 Mo maximum)."))
            return redirect("compta:compte_importer", pk=compte.pk)
        try:
            lignes, iban_lu, fmt = lire_extrait(fichier.name, fichier.read())
        except ErreurImport as e:
            messages.error(request, _("Lecture impossible : %(erreur)s") % {"erreur": e})
            return redirect("compta:compte_importer", pk=compte.pk)
        except Exception:
            messages.error(request, _("Format de fichier non reconnu (CODA, CAMT.053 XML ou CSV attendu)."))
            return redirect("compta:compte_importer", pk=compte.pk)
        if not lignes:
            messages.warning(request, _("Aucun mouvement trouvé dans ce fichier."))
            return redirect("compta:compte_importer", pk=compte.pk)
        lignes = [l for l in lignes if l["date"] >= compte.date_ouverture]
        lignes, _factures = _preparer(compte, lignes)
        request.session[cle] = {"lignes": _serialiser(lignes), "format": fmt, "fichier": fichier.name,
                                "iban": iban_lu}
        return redirect("compta:compte_importer", pk=compte.pk)

    donnees = request.session.get(cle)

    # --- 3. Validation ---
    if request.method == "POST" and request.POST.get("action") == "importer" and donnees:
        lignes = _deserialiser(donnees["lignes"])
        factures = {str(f.pk): f for f in _factures_ouvertes(compte.societe)} if compte.par_defaut else {}
        nb_mvt = nb_fact = 0
        with transaction.atomic():
            refs = _deja_importees(compte, [l["reference"] for l in lignes])
            for i, l in enumerate(lignes):
                if l["deja"] or l["reference"] in refs or not request.POST.get(f"importer_{i}"):
                    continue
                facture = factures.get(request.POST.get(f"facture_{i}") or "")
                if facture and l["montant"] > 0 and l["montant"] <= facture.reste_a_payer:
                    from facture.models import PaiementFacture
                    PaiementFacture.objects.create(
                        facture=facture, date=l["date"], montant=l["montant"], mode=PaiementFacture.Mode.VIREMENT,
                        reference=l["reference"][:100], cree_par=request.user,
                    )
                    facture.recalculer_paiement(facture.montant_non_ventile)
                    facture.save(update_fields=["statut_paiement", "montant_paye", "date_paiement", "updated_at"])
                    try:
                        from facture.views import _synchroniser_locations
                        _synchroniser_locations(facture)
                    except Exception:
                        pass
                    nb_fact += 1
                    continue
                contrepartie = (request.POST.get(f"contrepartie_{i}") or "").strip()[:10]
                if plan_du_pays(pays) and contrepartie:
                    contrepartie = compte_interne(contrepartie, pays) or contrepartie   # SKR03 → PCMN interne
                contrepartie = contrepartie or "499000"
                MouvementTresorerie.objects.create(
                    compte=compte, date=l["date"],
                    sens=MouvementTresorerie.Sens.ENTREE if l["montant"] > 0 else MouvementTresorerie.Sens.SORTIE,
                    montant=abs(l["montant"]), libelle=(l["libelle"] or _("Mouvement bancaire"))[:255],
                    compte_contrepartie=contrepartie, piece=l["reference"][-50:],
                    reference_import=l["reference"], contrepartie_nom=l["contrepartie_nom"],
                    contrepartie_iban=l["contrepartie_iban"],
                    remarques=l["communication"] if l["communication"] != l["libelle"] else "",
                    cree_par=request.user,
                )
                nb_mvt += 1
        request.session.pop(cle, None)
        _log(request, f"Import extrait bancaire {donnees.get('fichier', '')} – {compte} : "
                      f"{nb_mvt} mouvement(s), {nb_fact} facture(s) rapprochée(s)")
        messages.success(request, _("Extrait importé : %(mvt)s mouvement(s) enregistré(s), %(fact)s paiement(s) "
                                    "de facture rapproché(s).") % {"mvt": nb_mvt, "fact": nb_fact})
        return redirect("compta:compte_journal", pk=compte.pk)

    if request.method == "POST" and request.POST.get("action") == "annuler":
        request.session.pop(cle, None)
        return redirect("compta:compte_importer", pk=compte.pk)

    # --- 2. Aperçu ---
    if donnees:
        lignes = _deserialiser(donnees["lignes"])
        factures = _factures_ouvertes(compte.societe) if compte.par_defaut else []
        if plan_du_pays(pays):
            for l in lignes:   # contrepartie affichée dans le plan du pays (DE : SKR03)
                l["contrepartie"] = compte_national(l["contrepartie"], pays)[0]
        contexte.update({
            "lignes": lignes, "format": donnees["format"], "fichier": donnees["fichier"],
            "iban_lu": donnees.get("iban", ""),
            "iban_different": bool(donnees.get("iban") and compte.iban
                                   and donnees["iban"].replace(" ", "") != compte.iban.replace(" ", "")),
            "factures": factures,
            "total_entrees": sum((l["montant"] for l in lignes if l["montant"] > 0), Decimal("0")),
            "total_sorties": sum((-l["montant"] for l in lignes if l["montant"] < 0), Decimal("0")),
            "nb_a_importer": sum(1 for l in lignes if l["importer"]),
        })
    return render(request, "compta/import_extrait.html", contexte)
