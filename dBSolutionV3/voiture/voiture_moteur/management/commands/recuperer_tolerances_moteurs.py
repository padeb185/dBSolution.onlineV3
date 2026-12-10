"""
Remplit le référentiel des tolérances constructeur de métrologie (ToleranceMoteur), par constructeur et par moteur.

Sources :
  --metrologies : les métrologies moteur enregistrées (tolérances saisies sur l'intervention, moteur lié) ;
                  la plus récente par motoriste + code moteur ;
  --csv fichier : motoriste;code_moteur;source;<champs>  (en-têtes : noms des champs, avec ou sans « tol_ »,
                  ex. chemise_diametre_min ; virgule ou point décimal ; code_moteur vide = règles générales).
Seuls les champs vides sont remplis, sauf avec --ecraser.
--exporter fichier : écrit le référentiel d'un tenant au même format (pour le recopier dans un autre tenant).

Exemples :
    python manage.py recuperer_tolerances_moteurs --all --metrologies
    python manage.py recuperer_tolerances_moteurs --tenant carscosts --csv tolerances.csv --dry-run
    python manage.py recuperer_tolerances_moteurs --tenant carscosts --exporter tolerances.csv
"""
import csv
from decimal import Decimal, InvalidOperation

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_moteur.models import ToleranceMoteur
from voiture.voiture_moteur.tolerances import CHAMPS, enregistrer_tolerances, normaliser_code, normaliser_motoriste


class _DryRun(Exception):
    pass


def _dec(v):
    if v in (None, ""):
        return None
    try:
        d = Decimal(str(v).replace(",", ".").strip())
    except InvalidOperation:
        return None
    return d.quantize(Decimal("0.01")) if d >= 0 else None


def _champ(entete):
    e = (entete or "").strip().lower()
    if e in CHAMPS:
        return e
    if f"tol_{e}" in CHAMPS:
        return f"tol_{e}"
    return None


class Command(BaseCommand):
    help = "Référentiel des tolérances constructeur de métrologie : métrologies existantes, CSV, export."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--metrologies", action="store_true", help="Reprendre les tolérances des métrologies")
        parser.add_argument("--csv", help="Fichier CSV à importer (séparateur ;)")
        parser.add_argument("--exporter", help="Fichier CSV à écrire (un seul tenant)")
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
        if not (opts["metrologies"] or opts["csv"] or opts["exporter"]):
            raise CommandError("Préciser --metrologies, --csv <fichier> et/ou --exporter <fichier>")
        if opts["exporter"] and len(tenants) != 1:
            raise CommandError("--exporter : un seul tenant")

        lignes_csv = self._lire_csv(opts["csv"]) if opts["csv"] else []

        for tenant in tenants:
            with tenant_context(tenant):
                if opts["exporter"]:
                    self._exporter(opts["exporter"])
                    continue
                try:
                    with transaction.atomic():
                        st = {"crees_ou_completes": 0, "valeurs": 0}
                        for motoriste, code, source, valeurs in lignes_csv:
                            self._enregistrer(st, motoriste, code, valeurs, source, opts["ecraser"])
                        if opts["metrologies"]:
                            for motoriste, code, source, valeurs in self._depuis_metrologies():
                                self._enregistrer(st, motoriste, code, valeurs, source, opts["ecraser"])
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    pass
                self.stdout.write(f"{tenant.schema_name} : {st['crees_ou_completes']} référence(s), "
                                  f"{st['valeurs']} valeur(s){' (dry-run)' if opts['dry_run'] else ''}")

    @staticmethod
    def _enregistrer(st, motoriste, code, valeurs, source, ecraser):
        ref, n = enregistrer_tolerances(motoriste, code, valeurs, source=source, ecraser=ecraser)
        if ref is not None and n:
            st["crees_ou_completes"] += 1
            st["valeurs"] += n

    def _lire_csv(self, chemin):
        lignes = []
        try:
            with open(chemin, newline="", encoding="utf-8-sig") as f:
                for row in csv.DictReader(f, delimiter=";"):
                    valeurs = {c: _dec(v) for k, v in row.items() if (c := _champ(k))}
                    valeurs = {c: v for c, v in valeurs.items() if v is not None}
                    if row.get("motoriste") and valeurs:
                        lignes.append((row["motoriste"], row.get("code_moteur") or "", row.get("source") or "",
                                       valeurs))
        except OSError as e:
            raise CommandError(f"CSV illisible : {e}")
        self.stdout.write(f"CSV : {len(lignes)} ligne(s)")
        return lignes

    @staticmethod
    def _depuis_metrologies():
        from maintenance.autres_interventions.moteur.metrologie_moteur.models import MetrologieMoteur
        vus = set()
        for m in (MetrologieMoteur.objects.filter(moteur_lie__isnull=False).select_related("moteur_lie")
                  .order_by("-id")):
            moteur = m.moteur_lie
            cle = (normaliser_motoriste(moteur.motoriste), normaliser_code(moteur.code_moteur))
            if cle in vus:
                continue
            valeurs = {c: getattr(m, c) for c in CHAMPS if getattr(m, c, None) is not None}
            if valeurs:
                vus.add(cle)
                date = m.created_at or m.date
                source = f"Métrologie {m.voiture_exemplaire.immatriculation if m.voiture_exemplaire_id else ''}" \
                         f" du {date:%d/%m/%Y}" if date else "Métrologie"
                yield moteur.motoriste, moteur.code_moteur, source, valeurs

    def _exporter(self, chemin):
        with open(chemin, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["motoriste", "code_moteur", "source", *CHAMPS])
            n = 0
            for t in ToleranceMoteur.objects.all():
                w.writerow([t.motoriste, t.code_moteur, t.source,
                            *[("" if getattr(t, c) is None else str(getattr(t, c))) for c in CHAMPS]])
                n += 1
        self.stdout.write(f"{n} référence(s) exportée(s) dans {chemin}")
