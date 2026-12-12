# -*- coding: utf-8 -*-
"""
Liens boîte ↔ moteur déduits des modèles du référentiel.

Chaque modèle (ligne modèle › génération › phase › variante) porte ses moteurs (MoteurVoiture.voitures_modeles)
et ses boîtes (VoitureBoite.voitures_modeles) : une boîte est associée aux moteurs des modèles où elle est montée.
Les liens manquants sont ajoutés ; les liens devenus obsolètes ne sont retirés que pour les boîtes produites par
le référentiel (génériques ou références réelles) — les boîtes saisies à la main gardent tous leurs liens.
"""
from collections import defaultdict


def paires_boite_moteur(liens_boite_modele, liens_moteur_modele):
    """{(boite_id, moteur_id)} à partir des liens (boite_id, modele_id) et (moteur_id, modele_id)."""
    moteurs_par_modele = defaultdict(set)
    for moteur_id, modele_id in liens_moteur_modele:
        moteurs_par_modele[modele_id].add(moteur_id)
    return {(boite_id, moteur_id)
            for boite_id, modele_id in liens_boite_modele
            for moteur_id in moteurs_par_modele.get(modele_id, ())}


def lier_boites_moteurs(enregistrer=True):
    """Ajoute les liens boîte ↔ moteur manquants dans le tenant courant ; retourne le nombre de liens ajoutés."""
    from voiture.voiture_boite.models import VoitureBoite
    from voiture.voiture_moteur.models import MoteurVoiture

    paires = paires_boite_moteur(
        VoitureBoite.voitures_modeles.through.objects.values_list("voitureboite_id", "voituremodele_id"),
        MoteurVoiture.voitures_modeles.through.objects.values_list("moteurvoiture_id", "voituremodele_id"),
    )
    Lien = VoitureBoite.voitures_moteurs.through
    existants = set(Lien.objects.values_list("voitureboite_id", "moteurvoiture_id"))
    nouveaux = paires - existants
    # liens obsolètes : boîtes du référentiel qui ne sont plus montées avec ce moteur sur aucun modèle
    from voiture.voiture_boite.data.boites_auto import noms_referentiel
    noms = noms_referentiel()
    referentiel = {b.pk for b in VoitureBoite.objects.filter(voitures_exemplaires__isnull=True)
                   .only("pk", "fabricant", "nom_du_type")
                   if ((b.fabricant or "").casefold(), (b.nom_du_type or "").casefold()) in noms}
    obsoletes = {(b, m) for b, m in existants - paires if b in referentiel}
    if enregistrer:
        if nouveaux:
            Lien.objects.bulk_create([Lien(voitureboite_id=b, moteurvoiture_id=m) for b, m in nouveaux],
                                     batch_size=2000, ignore_conflicts=True)
        for b in {b for b, _ in obsoletes}:
            Lien.objects.filter(voitureboite_id=b,
                                moteurvoiture_id__in=[m for bb, m in obsoletes if bb == b]).delete()
    return len(nouveaux)
