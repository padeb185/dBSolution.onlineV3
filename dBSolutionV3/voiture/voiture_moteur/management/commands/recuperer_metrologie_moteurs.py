"""
Récupère la métrologie constructeur (alésage, course, taux de compression) des moteurs existants.

Sources, dans l'ordre :
  1. les métrologies moteur déjà enregistrées (cotes constructeur saisies : alésage, course, taux) ;
  2. un fichier CSV  (--csv fichier.csv : motoriste;code_moteur;alesage_mm;course_mm;taux_compression) ;
  3. le référentiel voiture/voiture_moteur/data/cotes.py (familles de moteurs : EA888, B48, K9K, DV6…) ;
  4. les moteurs de même motoriste + code moteur (une fiche renseignée complète les autres) ;
  5. une seule cote connue + cylindrée + nombre de cylindres : l'autre est calculée ;
  6. moteurs rotatifs (Wankel) : trochoïde R / e / b du référentiel data/wankel.py (pas d'alésage × course).
Seuls les champs vides sont remplis, sauf avec --ecraser.

Exemples :
    python manage.py recuperer_metrologie_moteurs --all
    python manage.py recuperer_metrologie_moteurs --tenant carscosts --dry-run
    python manage.py recuperer_metrologie_moteurs --all --csv cotes.csv
"""
import csv
from decimal import Decimal, InvalidOperation

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_moteur.data.cotes import cotes_pour
from voiture.voiture_moteur.data.wankel import dec as _dec_wankel, wankel_pour
from voiture.voiture_moteur.models import MoteurVoiture

CHAMPS = ("alesage_mm", "course_mm", "taux_compression")
CHAMPS_WANKEL = ("rayon_generateur_mm", "excentricite_mm", "largeur_rotor_mm")


class _DryRun(Exception):
    pass


def _dec(v, places="0.01"):
    if v in (None, ""):
        return None
    try:
        d = Decimal(str(v).replace(",", ".").strip())
    except InvalidOperation:
        return None
    return d.quantize(Decimal(places)) if d > 0 else None


def _cle(motoriste, code):
    return ((motoriste or "").strip().casefold(), (code or "").strip().casefold())


class Command(BaseCommand):
    help = "Remplit alésage, course et taux de compression des moteurs existants (métrologies, CSV, référentiel)."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--csv", help="Fichier CSV motoriste;code_moteur;alesage_mm;course_mm;taux_compression")
        parser.add_argument("--ecraser", action="store_true", help="Remplacer aussi les valeurs déjà renseignées")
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

        externes = {}
        if opts["csv"]:
            externes.update(self._lire_csv(opts["csv"]))

        for tenant in tenants:
            with tenant_context(tenant):
                try:
                    with transaction.atomic():
                        st = self._recuperer(externes, opts["ecraser"])
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] moteurs complétés {st['moteurs']} | depuis métrologies {st['metrologie']} | "
                f"CSV / référentiel {st['externe']} | même code moteur {st['code']} | calculés {st['calcul']} | "
                f"Wankel (R / e / b) {st['wankel']}"
            ))

    def _lire_csv(self, chemin):
        res = {}
        try:
            with open(chemin, encoding="utf-8-sig") as f:
                echantillon = f.read(2048)
                f.seek(0)
                sep = ";" if echantillon.count(";") >= echantillon.count(",") else ","
                for ligne in csv.DictReader(f, delimiter=sep):
                    ligne = {(k or "").strip().lower(): v for k, v in ligne.items()}
                    cle = _cle(ligne.get("motoriste"), ligne.get("code_moteur"))
                    if all(cle):
                        res[cle] = (ligne.get("alesage_mm"), ligne.get("course_mm"), ligne.get("taux_compression"))
        except OSError as e:
            raise CommandError(f"CSV illisible : {e}")
        self.stdout.write(f"CSV : {len(res)} moteur(s) lu(s)")
        return res

    def _recuperer(self, externes, ecraser):
        st = {"moteurs": 0, "metrologie": 0, "externe": 0, "code": 0, "calcul": 0, "wankel": 0}
        moteurs = {m.pk: m for m in MoteurVoiture.objects.all()}
        origine = {}   # pk -> source de la première valeur trouvée

        def poser(m, valeurs, source):
            change = False
            for champ, v in zip(CHAMPS, valeurs):
                v = _dec(v, "0.1" if champ == "taux_compression" else "0.01")
                if v is not None and (ecraser or getattr(m, champ) is None) and getattr(m, champ) != v:
                    setattr(m, champ, v)
                    change = True
            if change:
                origine.setdefault(m.pk, source)
            return change

        # 1. Métrologies déjà saisies (la plus récente d'abord)
        try:
            from maintenance.autres_interventions.moteur.metrologie_moteur.models import MetrologieMoteur
            from maintenance.autres_interventions.moteur.moteur_lie import moteur_actuel
            vus = set()
            for mt in MetrologieMoteur.objects.order_by("-id"):
                if not (mt.alesage_nominal or mt.course_nominale or mt.taux_compression_constructeur):
                    continue
                m = moteurs.get(mt.moteur_lie_id) or (moteur_actuel(mt.voiture_exemplaire_id)
                                                      if mt.voiture_exemplaire_id else None)
                if m is None or m.pk in vus:
                    continue
                m = moteurs.get(m.pk, m)
                vus.add(m.pk)
                poser(m, (mt.alesage_nominal, mt.course_nominale, mt.taux_compression_constructeur), "metrologie")
        except Exception as e:   # module métrologie absent : on continue avec les autres sources
            self.stdout.write(self.style.WARNING(f"Métrologies non lues : {e}"))

        # 2-3. CSV puis référentiel des familles de moteurs (cotes officielles, contrôlées par la cylindrée)
        for m in moteurs.values():
            valeurs = externes.get(_cle(m.motoriste, m.code_moteur))
            if not valeurs:
                r = cotes_pour(m.motoriste, m.code_moteur, m.cylindree_l, m.nombre_cylindres, m.carburant)
                valeurs = r[:3] if r else None
            if valeurs:
                poser(m, valeurs, "externe")

        # 4. Même motoriste + code moteur
        par_code = {}
        for m in moteurs.values():
            if any(getattr(m, c) for c in CHAMPS):
                par_code.setdefault(_cle(m.motoriste, m.code_moteur), m)
        for m in moteurs.values():
            ref = par_code.get(_cle(m.motoriste, m.code_moteur))
            if ref is not None and ref.pk != m.pk:
                ecr = ecraser
                ecraser = False   # on ne remplace jamais une fiche par une autre fiche
                poser(m, tuple(getattr(ref, c) for c in CHAMPS), "code")
                ecraser = ecr

        # 5. Cote manquante calculée (cylindrée = π/4 × D² × C × n)
        try:
            from maintenance.autres_interventions.moteur.metrologie_moteur.models import calcul_cylindree
        except Exception:
            calcul_cylindree = None
        for m in moteurs.values():
            if calcul_cylindree and m.cylindree_l and m.nombre_cylindres and bool(m.alesage_mm) != bool(m.course_mm):
                d, c, _v = calcul_cylindree(m.alesage_mm, m.course_mm, Decimal(str(m.cylindree_l)) * 1000,
                                            m.nombre_cylindres)
                if poser(m, (d, c, None), "calcul"):
                    st["calcul"] += 1

        # 6. Moteurs rotatifs (Wankel) : trochoïde R / e / b
        wankel = []
        for m in moteurs.values():
            r = wankel_pour(m.motoriste, m.code_moteur)
            if not r:
                continue
            change = False
            for champ, v in zip(CHAMPS_WANKEL, (_dec_wankel(r[0]), _dec_wankel(r[1]), _dec_wankel(r[2]))):
                if (ecraser or getattr(m, champ) is None) and getattr(m, champ) != v:
                    setattr(m, champ, v)
                    change = True
            if change:
                wankel.append(m)
        MoteurVoiture.objects.bulk_update(wankel, list(CHAMPS_WANKEL), batch_size=500)
        st["wankel"] = len(wankel)

        a_enregistrer = [m for m in moteurs.values() if m.pk in origine]
        for m in a_enregistrer:
            st[origine[m.pk]] += 1 if origine[m.pk] != "calcul" else 0
        MoteurVoiture.objects.bulk_update(a_enregistrer, list(CHAMPS), batch_size=500)
        st["moteurs"] = len(a_enregistrer)
        return st
