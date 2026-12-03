"""
Crée les systèmes de freinage d'origine (avant / arrière) et les lie aux modèles de voiture
(marque, modèle, génération, phase, variante) d'après le référentiel
voiture/voiture_freins_av/data/freins.py (cotes du catalogue Brembo).

Un même système (même désignation) est réutilisé pour tous les modèles qu'il équipe ;
une variante peut recevoir plusieurs systèmes (selon équipement, marché ou date).
Les systèmes existants ne sont jamais modifiés : seuls les liens manquants sont ajoutés.
Les freins à tambours sont créés dans le catalogue des tambours (voiture_freins_tambours).

Exemples :
    python manage.py recuperer_freins_modeles --all
    python manage.py recuperer_freins_modeles --tenant carscosts --dry-run
    python manage.py recuperer_freins_modeles --all --marque Peugeot --marque Renault
    python manage.py recuperer_freins_modeles --all --remplacer-anciens

--remplacer-anciens : retire d'un modèle les systèmes créés par une version précédente du
référentiel (remarque « Source : catalogue Brembo ») qui ne correspondent plus (ex : désignation
sans perçage), puis supprime ceux qui n'équipent plus aucun modèle ni aucun exemplaire.
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_freins_ar.models import VoitureFreinsAR
from voiture.voiture_freins_av.data.freins import designation, freins_pour
from voiture.voiture_freins_av.models import VoitureFreinsAV
from voiture.voiture_freins_tambours.models import VoitureFreinsTambour
from voiture.voiture_modele.models import VoitureModele

SOURCE = "Source : catalogue Brembo (référentiel CarsCosts)."


class _DryRun(Exception):
    pass


def _champs(spec, suffixe):
    """Traduit une spécification du référentiel en champs du modèle AV (suffixe 'av') ou AR ('ar')."""
    rem = " ".join(p for p in (spec.get("remarques"), SOURCE) if p)
    fixation = {
        "nombre_trous": spec.get("nombre_trous"),
        "entraxe": spec.get("entraxe"),
        "alesage": spec.get("alesage"),
    }
    if spec["type_frein"] == "TAMBOUR":
        # Tambours : fiche du catalogue des tambours (voiture_freins_tambours), essieu AV ou AR
        return {
            "essieu": suffixe.upper(),
            "diametre_tambour": spec.get("diametre_tambour"),
            "diametre_max_tambour": spec.get("diametre_max_tambour"),
            "remarques": rem,
            **fixation,
        }
    return {
        "type_frein": "DISQUE",
        f"type_disques_{suffixe}": spec["type_disques"],
        f"frein_{suffixe}_matiere": spec.get("matiere") or "ACIER",
        f"taille_disque_{suffixe}": spec.get("diametre"),
        f"epaisseur_disque_{suffixe}": spec.get("epaisseur"),
        f"epaisseur_min_disque_{suffixe}": spec.get("epaisseur_min"),
        "marque_etrier": spec.get("marque_etrier") or "",
        "nombre_pistons": spec.get("nombre_pistons"),
        "remarques": rem,
        **fixation,
    }


class Command(BaseCommand):
    help = "Crée et lie les systèmes de freinage AV/AR d'origine aux modèles de voiture (référentiel)."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--marque", action="append", dest="marques", default=[],
                            help="Limiter à une ou plusieurs marques")
        parser.add_argument("--dry-run", action="store_true")
        parser.add_argument("--remplacer-anciens", action="store_true",
                            help="Remplace les systèmes issus d'une version précédente du référentiel")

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

        for tenant in tenants:
            with tenant_context(tenant):
                try:
                    with transaction.atomic():
                        st = self._traiter(tenant, opts["marques"], opts["remplacer_anciens"])
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] modèles couverts {st['modeles']}/{st['total']} | "
                f"systèmes AV créés {st['av']} | AR créés {st['ar']} | tambours créés {st['tambours']} | liens ajoutés {st['liens']} | "
                f"liens retirés {st['retires']} | anciens systèmes supprimés {st['supprimes']} | "
                f"systèmes complétés {st['completes']}"
            ))

    def _systeme(self, classe, societe, spec, essieu, cache, st, cle_st):
        nom = designation(spec, essieu)
        if nom in cache:
            return cache[nom]
        champs = _champs(spec, essieu.lower())
        if spec["type_frein"] == "TAMBOUR":
            classe, cle_st, cache = VoitureFreinsTambour, "tambours", cache.setdefault("_tambours", {})
            if nom in cache:
                return cache[nom]
        obj = classe.objects.filter(societe=societe, designation=nom).first()
        if obj is None:
            obj = classe.objects.create(societe=societe, designation=nom, **champs)
            st[cle_st] += 1
        else:
            # Système déjà présent : complète les valeurs manquantes (dimensions, perçage…)
            # sans écraser ce que l'utilisateur a saisi.
            manquants = [c for c, v in champs.items()
                         if v not in (None, "") and getattr(obj, c) in (None, "")]
            if manquants:
                for c in manquants:
                    setattr(obj, c, champs[c])
                obj.save(update_fields=manquants)
                st["completes"] += 1
        cache[nom] = obj
        return obj

    def _traiter(self, tenant, marques, remplacer=False):
        st = {"modeles": 0, "total": 0, "av": 0, "ar": 0, "tambours": 0, "liens": 0, "retires": 0, "supprimes": 0, "completes": 0}
        candidats = {VoitureFreinsAV: set(), VoitureFreinsAR: set(), VoitureFreinsTambour: set()}
        qs = VoitureModele.objects.select_related("voiture_marque")
        if marques:
            qs = qs.filter(voiture_marque__nom_marque__in=marques)
        cache_av, cache_ar = {}, {}
        for vm in qs:
            st["total"] += 1
            res = freins_pour(vm.voiture_marque.nom_marque if vm.voiture_marque else "",
                              vm.nom_modele, vm.generation, vm.phase, vm.nom_variante)
            if not res:
                continue
            st["modeles"] += 1
            av, ar = res
            for classe, specs, essieu, cache, cle in ((VoitureFreinsAV, av, "AV", cache_av, "av"),
                                                      (VoitureFreinsAR, ar, "AR", cache_ar, "ar")):
                gardes = set()
                for spec in specs:
                    s = self._systeme(classe, tenant, spec, essieu, cache, st, cle)
                    gardes.add(s.pk)
                    if not s.voitures_modeles.filter(pk=vm.pk).exists():
                        s.voitures_modeles.add(vm)
                        st["liens"] += 1
                if remplacer:
                    for cl, filtre in ((classe, {}), (VoitureFreinsTambour, {"essieu": essieu})):
                        anciens = cl.objects.filter(societe=tenant, voitures_modeles=vm, remarques__contains=SOURCE,
                                                    **filtre).exclude(pk__in=gardes)
                        for ancien in anciens:
                            ancien.voitures_modeles.remove(vm)
                            candidats[cl].add(ancien.pk)
                            st["retires"] += 1
        for classe, pks in candidats.items():
            orphelins = classe.objects.filter(pk__in=pks, voitures_modeles__isnull=True,
                                              voitures_exemplaires__isnull=True)
            st["supprimes"] += orphelins.count()
            orphelins.delete()
        return st
