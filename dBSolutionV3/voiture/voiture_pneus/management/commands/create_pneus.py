"""
Crée / met à jour le référentiel des pneus (liste des pneus) pour un ou plusieurs tenants,
comme create_moteur / create_boite_vitesse.

Données : voiture/voiture_pneus/data/<manufacturier>.py (michelin.py, pirelli.py : gamme, dimension,
indice de charge, indice de vitesse, marquages, homologations constructeur), complétables par CSV.
Tous les fichiers de data/ enregistrés dans tous_les_pneus() sont chargés, y compris les pneus de collection
(ancetres.py) et les applications par véhicule du sélecteur Michelin Classic (michelin_classic.py) : les véhicules
indiqués sont ajoutés aux remarques de la fiche pneu (« Monte d'origine : … »).

Exemples :
    python manage.py create_pneus --all
    python manage.py create_pneus --tenant carscosts --gamme "Pilot Sport 5" --dry-run
    python manage.py create_pneus --all --manufacturier PIRELLI
    python manage.py create_pneus --all --manufacturier MICHELIN --gamme XAS --dry-run   (Michelin Classic)
    python manage.py create_pneus --all --csv pneus.csv
        CSV (séparateur ; ou ,) : manufacturier;gamme;type;dimension
        ex. MICHELIN;Pilot Sport 5;ete;245/40R19 98Y XL
            CONTINENTAL;PremiumContact 7;ete;205/55R16 91V

Prix approximatif (data/prix.py : relevé ou estimation) et homologation constructeur renseignés.
Un pneu du référentiel = pneu de la société non lié à un exemplaire ; clé : manufacturier, gamme,
dimension, indices et homologation. Les pneus saisis ou montés sur un véhicule ne sont jamais modifiés.
"""
import csv

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from maintenance.choices import FabricantPneus
from societe.models import Societe
from voiture.progression import Progression
from voiture.voiture_pneus.data import tous_les_pneus
from voiture.voiture_pneus.data.michelin import analyser
from voiture.voiture_pneus.data.prix import prix_indicatif
from voiture.voiture_pneus.models import VoiturePneus

TYPES = set(VoiturePneus.TypePneus.values)
CHARGES = set(VoiturePneus.IndiceCharge.values)
VITESSES = set(VoiturePneus.IndiceVitesse.values)
MANUFACTURIERS = {c.casefold(): c for c in FabricantPneus.values} | \
                 {str(l).casefold(): c for c, l in FabricantPneus.choices}


def _remarques(d):
    parties = []
    if d.get("marquages"):
        parties.append(f"Marquages : {d['marquages']}")
    if d.get("homologation"):
        parties.append(f"Homologation : {d['homologation']}")
    if d.get("vehicules"):
        parties.append(f"Monte d'origine : {d['vehicules']}")
    if d.get("vehicules_dimension"):
        # même dimension et indices au moins égaux chez un autre manufacturier ou dans une autre gamme
        parties.append(f"Convient aussi (même dimension que la monte de) : {d['vehicules_dimension']}")
    parties.append("Référentiel catalogue (données indicatives)")
    return " · ".join(parties)


def lire_csv(chemin):
    res, erreurs = [], []
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        echantillon = f.read(2048)
        f.seek(0)
        dialecte = csv.Sniffer().sniff(echantillon, delimiters=";,")
        for n, ligne in enumerate(csv.reader(f, dialecte), 1):
            if not ligne or ligne[0].strip().casefold() in ("manufacturier", "#"):
                continue
            try:
                fab, gamme, typ, dim = (c.strip() for c in ligne[:4])
            except ValueError:
                erreurs.append(f"ligne {n} : 4 colonnes attendues")
                continue
            d = analyser(dim)
            code = MANUFACTURIERS.get(fab.casefold())
            if not d or not code or typ not in TYPES:
                erreurs.append(f"ligne {n} : {';'.join(ligne)}")
                continue
            res.append({"manufacturier": code, "nom_type": gamme[:50], "type_pneus": typ, **d})
    return res, erreurs


class _DryRun(Exception):
    pass


class Command(BaseCommand):
    help = "Crée ou met à jour la liste des pneus (référentiels Michelin, Pirelli, marques européennes, américaines, asiatiques… + CSV) pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--gamme", action="append", dest="gammes", default=[], help="Limiter à une gamme")
        parser.add_argument("--manufacturier", action="append", dest="manufacturiers", default=[],
                            help="Limiter à un manufacturier (MICHELIN, PIRELLI…)")
        parser.add_argument("--csv", dest="csv", help="Fichier CSV supplémentaire (manufacturier;gamme;type;dimension)")
        parser.add_argument("--sans-referentiel", "--sans-michelin", action="store_true", dest="sans_referentiel",
                            help="N'importer que le CSV")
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

        donnees = [] if opts["sans_referentiel"] else tous_les_pneus()
        if opts["csv"]:
            extra, erreurs = lire_csv(opts["csv"])
            donnees += extra
            for e in erreurs[:20]:
                self.stdout.write(self.style.WARNING(f"  CSV ignoré — {e}"))
        if opts["manufacturiers"]:
            codes = {MANUFACTURIERS.get(m.casefold(), m.upper()) for m in opts["manufacturiers"]}
            donnees = [d for d in donnees if d["manufacturier"] in codes]
        if opts["gammes"]:
            filtre = {g.casefold() for g in opts["gammes"]}
            donnees = [d for d in donnees
                       if any(d["nom_type"].casefold() == g or d["nom_type"].casefold().startswith(g + " ")
                              for g in filtre)]       # « P Zero (PZ4) » inclut « P Zero (PZ4) Run Flat »
        # indices vides admis : pneus diagonaux anciens (tables de charge, pas d'indice)
        invalides = [d for d in donnees if d["indice_charge"] not in CHARGES | {""} or d["indice_vitesse"] not in VITESSES | {""}]
        donnees = [d for d in donnees if d not in invalides]
        if invalides:
            self.stdout.write(self.style.WARNING(
                f"  {len(invalides)} pneus ignorés (indice hors liste) : "
                + ", ".join(f"{d['nom_type']} {d['pneus_largeur']}/{d['pneus_hauteur']}R{d['pneus_jante']} "
                            f"{d['indice_charge']}{d['indice_vitesse']}" for d in invalides[:10])))

        for tenant in tenants:
            st = {"crees": 0, "maj": 0}
            with tenant_context(tenant):
                barre = Progression(len(donnees), f"[{tenant.schema_name}] pneus")
                try:
                    with transaction.atomic():
                        for d in donnees:
                            self._pneu(tenant, d, st)
                            barre.avancer()
                        barre.terminer()
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(f"[{tenant.schema_name}] pneus +{st['crees']} | maj {st['maj']}"))

    @staticmethod
    def _pneu(tenant, d, st):
        cle = dict(societe=tenant, manufacturier=d["manufacturier"], nom_type=d["nom_type"],
                   pneus_largeur=d["pneus_largeur"], pneus_hauteur=d["pneus_hauteur"], pneus_jante=d["pneus_jante"],
                   indice_charge=d["indice_charge"], indice_vitesse=d["indice_vitesse"],
                   numero_oem=d["numero_oem"] or None)
        prix = prix_indicatif(d["manufacturier"], d["nom_type"], d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"])
        valeurs = {"type_pneus": d["type_pneus"], "remarques": _remarques(d),
                   "homologation": (d.get("homologation") or "")[:150],
                   "prix_indicatif": prix["prix"] if prix else None, "prix_mode": prix["mode"] if prix else ""}
        obj = (VoiturePneus.objects.filter(voitures_exemplaires__isnull=True, **cle)
               .order_by("created_at").first())
        if obj is None:
            VoiturePneus.objects.create(emplacement=VoiturePneus.EmplacementPneus.AVANT_ET_ARRIERE,
                                        kilometre_pneus_av=0, kilometre_pneus_ar=0, **cle, **valeurs)
            st["crees"] += 1
        else:
            diff = {k: v for k, v in valeurs.items() if getattr(obj, k) != v}
            if obj.remarques and "Référentiel catalogue" not in obj.remarques:
                diff.pop("remarques", None)        # remarques saisies au garage conservées
            if obj.prix_mode == "saisie":
                diff.pop("prix_indicatif", None)   # prix saisi au garage conservé
                diff.pop("prix_mode", None)
            if diff:
                VoiturePneus.objects.filter(pk=obj.pk).update(**diff)
                st["maj"] += 1
