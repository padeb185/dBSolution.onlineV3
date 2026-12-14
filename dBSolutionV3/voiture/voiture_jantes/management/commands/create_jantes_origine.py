"""
Crée / met à jour le référentiel des jantes d'origine et les lie aux modèles (voitures_modeles).

Données : voiture/voiture_jantes/data/ (une génération → fixation commune + tailles d'origine sourcées).
Chaque taille devient une jante du référentiel (fabricant « Constructeur (origine) », référentiel = vrai),
liée aux modèles CarsCosts de la génération dont la puissance correspond (voir data/_outils.py).

Exemples :
    python manage.py create_jantes_origine --all
    python manage.py create_jantes_origine --tenant carscosts --dry-run
    python manage.py create_jantes_origine --all --marque Volkswagen --purger
"""
import re
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import Q
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_jantes.data import JANTES_ORIGINE
from voiture.voiture_jantes.data._outils import analyser_jante, taille_concerne
from voiture.voiture_jantes.models import FabricantJante, MatiereJante, VoitureJante


class _DryRun(Exception):
    pass


def code_referentiel(g, t):
    return "|".join([g.marque, g.modele, g.generation, g.libelle, g.variantes, t.jante, t.jante_ar]).casefold()[:120]


def modeles_de(g):
    from voiture.voiture_modele.models import VoitureModele
    qs = VoitureModele.objects.filter(
        voiture_marque__nom_marque__iexact=g.marque, nom_modele__iexact=g.modele, generation__iexact=g.generation,
    )
    if g.phase:
        qs = qs.filter(phase=g.phase)
    a, b = g.annees
    if a:
        qs = qs.filter(annee_debut__gte=a)
    if b:
        qs = qs.filter(annee_debut__lte=b)
    res = []
    for m in qs:
        v = m.nom_variante or ""
        if g.variantes and not re.search(g.variantes, v, re.I):
            continue
        if g.exclure and re.search(g.exclure, v, re.I):
            continue
        res.append(m)
    return res


def cle_voisine(g, t):
    """Même monte, même page source : partagée par des modèles voisins (S 63 / S 65…)."""
    return (g.marque, g.generation, g.source, t.jante, t.jante_ar, tuple(t.kw))


_PHASES = {}
for _g in JANTES_ORIGINE:
    _PHASES.setdefault((_g.marque, _g.modele, _g.generation), set()).add(_g.phase or "")


def nom_jante(g):
    """« Porsche Macan 95B phase 1 » : la phase est ajoutée quand la génération en a plusieurs dans les données."""
    libelle = g.libelle or ""
    if g.phase and "phase" not in libelle.lower() and len(_PHASES.get((g.marque, g.modele, g.generation), ())) > 1:
        libelle = f"{libelle} phase {g.phase}".strip()
    return " ".join(x for x in (g.marque, g.modele, g.generation, libelle) if x)


def valeurs_jante(g, t):
    l_av, p_av, d_av, et_av = analyser_jante(t.jante)
    l_ar, p_ar, d_ar, et_ar = analyser_jante(t.jante_ar) if t.jante_ar else (l_av, p_av, d_av, et_av)
    f = g.fixation
    nom = nom_jante(g)
    return dict(
        fabricant=FabricantJante.CONSTRUCTEUR_OEM, nom_modele=nom[:80], origine=True, competition=False,
        matiere=t.matiere if t.matiere in MatiereJante.values else MatiereJante.NON_PRECISEE,
        nombre_fixations=f.trous, entraxe_mm=Decimal(f.entraxe) if f.entraxe else None, alesage_mm=Decimal(f.alesage) if f.alesage else None,
        type_fixation=f.type_fixation, filetage=f.filetage, couple_serrage_nm=f.couple,
        diametre_av=d_av, largeur_av=l_av, profil=p_av, deport_av=et_av,
        diametre_ar=d_ar, largeur_ar=l_ar, profil_ar=p_ar, deport_ar=et_ar,
        pneu_av=t.pneu[:80], pneu_ar=(t.pneu_ar or t.pneu)[:80], quantite=4,
        source=g.source[:255], remarques=g.remarques, referentiel=True, societe=None,
    )


class Command(BaseCommand):
    help = "Crée ou met à jour le référentiel des jantes d'origine (liens jante → modèles) pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--marque", action="append", dest="marques", default=[])
        parser.add_argument("--purger", action="store_true",
                            help="Supprimer les jantes du référentiel qui ne sont plus dans les données (limité aux --marque données)")
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args, **opts):
        if opts["all"]:
            tenants = list(Societe.objects.exclude(schema_name=get_public_schema_name()))
        elif opts["tenants"]:
            tenants = list(Societe.objects.filter(schema_name__in=opts["tenants"]))
            manquants = set(opts["tenants"]) - {t.schema_name for t in tenants}
            if manquants:
                raise CommandError(f"Tenant(s) introuvable(s) : {', '.join(sorted(manquants))}")
        else:
            raise CommandError("Préciser --tenant <schema> ou --all")

        filtre = {m.casefold() for m in opts["marques"]}
        donnees = [g for g in JANTES_ORIGINE if not filtre or g.marque.casefold() in filtre]

        for tenant in tenants:
            st = {"crees": 0, "maj": 0, "liens": 0, "sans_modele": 0, "voisins": 0, "purges": 0}
            with tenant_context(tenant):
                try:
                    with transaction.atomic():
                        self._peupler(donnees, st, opts["purger"], filtre)
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] jantes d'origine +{st['crees']} | maj {st['maj']} | liens modèles {st['liens']}"
                f" | montes du modèle voisin {st['voisins']} | sans version CarsCosts {st['sans_modele']}"
                f" | supprimées {st['purges']}"
            ))

    def _peupler(self, donnees, st, purger, marques=frozenset()):
        codes = set()
        plan, servies = [], set()
        for g in donnees:
            modeles = modeles_de(g)
            for t in g.tailles:
                lies = [m for m in modeles if taille_concerne(t, m.nom_variante)]
                plan.append((g, t, lies))
                if lies:
                    servies.add(cle_voisine(g, t))
        for g, t, lies in plan:
            code = code_referentiel(g, t)
            jante = VoitureJante.objects.filter(referentiel=True, code_referentiel=code).first()
            if not lies:
                # Monte déjà rattachée au modèle voisin (même page source) ou sans variante CarsCosts :
                # pas de jante orpheline dans le référentiel.
                if cle_voisine(g, t) in servies:
                    st["voisins"] += 1
                else:
                    st["sans_modele"] += 1
                if jante is not None:
                    if jante.voitures_exemplaires.exists():
                        codes.add(code)
                        jante.voitures_modeles.clear()
                    else:
                        jante.delete()
                        st["purges"] += 1
                continue
            codes.add(code)
            valeurs = valeurs_jante(g, t)
            if jante is None:
                jante = VoitureJante(code_referentiel=code, **valeurs)
                jante.save()
                st["crees"] += 1
            else:
                for k, v in valeurs.items():
                    setattr(jante, k, v)
                jante.save()
                st["maj"] += 1
            jante.voitures_modeles.set(lies)
            st["liens"] += len(lies)
        if purger:
            qs = VoitureJante.objects.filter(referentiel=True).exclude(code_referentiel__in=codes)
            if marques:
                # --marque : purge limitée aux jantes de ces marques (code « marque|modèle|… »)
                filtre_marques = Q()
                for m in marques:
                    filtre_marques |= Q(code_referentiel__startswith=f"{m}|")
                qs = qs.filter(filtre_marques)
            # jantes montées sur un exemplaire : conservées, mais détachées des modèles
            gardees = qs.filter(voitures_exemplaires__isnull=False).distinct()
            for jante in gardees:
                jante.voitures_modeles.clear()
            qs = qs.exclude(pk__in=gardees.values("pk"))
            st["purges"] += qs.count()
            qs.delete()
