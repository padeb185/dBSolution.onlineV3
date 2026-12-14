# -*- coding: utf-8 -*-
"""
Jantes d'origine (référentiel) qui reçoivent un pneu donné : utilisé par la fiche d'un pneu.

Le pneu est rapproché des jantes par sa dimension (« 315/30 ZR21 » = « 315/30 R21 »), dans le pneu avant ou
arrière d'origine de la jante. La liste est ensuite restreinte :
  1. à la marque d'homologation du pneu (N0 → Porsche, * → BMW / Mini, MO → Mercedes…) ;
  2. si les remarques citent la monte d'origine (« Monte d'origine : Porsche 911 (992) S/T, GT3 »), au modèle
     et à la génération cités, puis aux versions citées quand il en reste.
Sans marque d'homologation ni monte d'origine, rien n'est proposé (dimension trop courante).
"""
import re

from django.db.models import Q

LIMITE_REQUETE = 600


def motif_dimension(largeur, hauteur, diametre):
    """Expression régulière (PostgreSQL et Python) d'une dimension, avec ou sans Z devant le R."""
    largeur, hauteur, diametre = (str(v or "").strip() for v in (largeur, hauteur, diametre))
    if not (largeur and diametre and hauteur):
        return None
    if not all(re.fullmatch(r"[\d.,]+", v) for v in (largeur, hauteur, diametre)):
        return None
    return rf"(^|[ ;]){re.escape(largeur)}/{re.escape(hauteur)} ?Z?R ?{re.escape(diametre)}([ ;]|$)"


def monte_origine(remarques):
    """« … Monte d'origine : Porsche 911 (992) S/T, GT3 ; Panamera (971, 2017–2022) · … »
    → [("911", {"992"}, ["S/T", "GT3"]), ("Panamera", {"971", "2017–2022"}, [])]."""
    m = re.search(r"Monte d'origine\s*:\s*([^·]+)", remarques or "")
    if not m:
        return []
    res = []
    for partie in m.group(1).split(";"):
        p = re.match(r"\s*(.+?)\s*\(([^)]*)\)\s*(.*)$", partie.strip())
        if not p:
            continue
        modele = re.sub(r"^(Porsche|BMW|Mercedes-Benz|Mercedes|Audi)\s+", "", p.group(1)).strip()
        gens = {g.strip() for g in p.group(2).split(",") if g.strip()}
        versions = [v.strip() for v in re.split(r",", p.group(3)) if v.strip() and "depuis" not in v]
        res.append((modele, gens, versions))
    return res


def _version_ok(nom_variante, versions):
    nv = (nom_variante or "").strip()
    return any(re.search(rf"(^|\s){re.escape(v)}(\s|$)", nv) for v in versions)


def jantes_pour_pneu(pneu, societe):
    """Lignes {jante, positions, modeles, dimension} triées par marque / modèle / génération."""
    from .models import VoitureJante

    motif = motif_dimension(pneu.pneus_largeur, pneu.pneus_hauteur, pneu.pneus_jante)
    montes = monte_origine(pneu.remarques)
    if not motif or not (pneu.homologation or montes):
        return []

    jantes = list(
        VoitureJante.objects.filter(Q(societe=societe) | Q(societe__isnull=True), referentiel=True)
        .filter(Q(pneu_av__iregex=motif) | Q(pneu_ar__iregex=motif))
        .prefetch_related("voitures_modeles__voiture_marque")[:LIMITE_REQUETE]
    )
    rx = re.compile(motif, re.IGNORECASE)

    def modeles_de(j):
        mods = list(j.voitures_modeles.all())
        if pneu.homologation:
            mods = [m for m in mods if pneu.homologue_pour(m.voiture_marque.nom_marque)]
        return mods

    candidats = [(j, modeles_de(j)) for j in jantes]
    candidats = [(j, mods) for j, mods in candidats if mods]

    # Restriction à la monte d'origine citée (modèle + génération, puis versions)
    for etape in ("generation", "version"):
        if not montes:
            break
        retenus = []
        for j, mods in candidats:
            ok = []
            for m in mods:
                for modele, gens, versions in montes:
                    if m.nom_modele.lower() not in modele.lower() or (gens and m.generation not in gens):
                        continue
                    if etape == "version" and versions and not _version_ok(m.nom_variante, versions):
                        continue
                    ok.append(m)
                    break
            if ok:
                retenus.append((j, ok))
        if retenus:
            candidats = retenus
        else:
            break

    lignes = []
    for j, mods in candidats:
        positions = []
        if rx.search(j.pneu_av or ""):
            positions.append(("AV", j.dimension_av))
        if j.est_decalee and rx.search(j.pneu_ar or ""):
            positions.append(("AR", j.dimension_ar))
        elif not j.est_decalee and not positions and rx.search(j.pneu_ar or ""):
            positions.append(("AV", j.dimension_av))
        groupes = {}
        for m in mods:
            cle = (m.voiture_marque.nom_marque, m.nom_modele, m.generation or "", m.phase or "")
            groupes.setdefault(cle, []).append(m.nom_variante or "")
        for (marque, modele, gen, phase), versions in groupes.items():
            lignes.append({
                "jante": j, "positions": positions, "marque": marque, "modele": modele, "generation": gen,
                "phase": phase, "versions": ", ".join(sorted({v for v in versions if v})),
            })
    lignes.sort(key=lambda l: (l["marque"], l["modele"], l["generation"], l["phase"], l["versions"]))
    return lignes
