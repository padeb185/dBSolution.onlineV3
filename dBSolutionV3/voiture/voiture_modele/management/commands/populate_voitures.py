"""
Script UNIQUE de peuplement du référentiel voitures : marques + modèles + liens moteurs, boîtes et embrayages.

Remplace : populate_marques / populate_carscosts / populate_campus / populate_rsrnurburg /
populatersrspa et create_modele / _all / _suite / _sup / _abarth (+ copies par tenant).

Données : voiture/voiture_modele/data/marques.py et voiture/voiture_modele/data/modeles.py

Exemples :
    python manage.py populate_voitures --tenant carscosts
    python manage.py populate_voitures --tenant campus --tenant rsrspa
    python manage.py populate_voitures --all
    python manage.py populate_voitures --tenant carscosts --marque Mini --dry-run

Les moteurs doivent exister dans le tenant (create_moteur) pour être liés ;
sinon ils sont signalés et le modèle est créé sans lien.
Idem pour les boîtes de vitesses (create_boite_vitesse, données voiture_boite/data/boites_auto.py) ;
les boîtes sont ensuite associées aux moteurs des mêmes modèles (voiture_boite/liens.py)
et les embrayages (create_embrayage, données voiture_embrayage/data/embrayages_auto.py).
"""
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import IntegrityError, ProgrammingError, connection, transaction
from django.db.models import Q
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_marque.models import VoitureMarque
from voiture.voiture_modele.data.marques import MARQUES
from voiture.voiture_modele.data.co2 import co2_variante
from voiture.voiture_modele.data.poids import poids_variante
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.models import VoitureModele
from voiture.voiture_moteur.models import MoteurVoiture
from voiture.voiture_boite.data.boites_auto import boites_de
from voiture.voiture_boite.models import VoitureBoite
from voiture.voiture_embrayage.data.embrayages_auto import embrayages_de
from voiture.voiture_embrayage.models import VoitureEmbrayage
from voiture.progression import Progression

CHAMPS = {
    # clé des données -> champ du modèle
    "portes": "nombre_portes",
    "places": "nbre_places",
    "reservoir": "taille_reservoir",
    "batterie": "capacite_batterie",
    "annee_debut": "annee_debut",
    "mois_debut": "mois_debut",
    "annee_fin": "annee_fin",
    "mois_fin": "mois_fin",
    "remarques": "remarques",
}
DEFAUTS_CREATION = {"nombre_portes": 5, "nbre_places": 5, "taille_reservoir": 0}


def _filtre_texte(champ, valeur):
    if valeur:
        return Q(**{f"{champ}__iexact": valeur})
    return Q(**{f"{champ}__isnull": True}) | Q(**{champ: ""})


class Command(BaseCommand):
    help = "Peuple marques, modèles (génération, phase, variante, années) et liens moteurs pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[],
                            help="schema_name du tenant (répétable)")
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--marque", action="append", dest="marques", default=[],
                            help="Limiter à une ou plusieurs marques")
        parser.add_argument("--sans-moteurs", action="store_true", help="Ne pas lier les moteurs")
        parser.add_argument("--sans-boites", action="store_true", help="Ne pas lier les boîtes de vitesses")
        parser.add_argument("--sans-embrayages", action="store_true", help="Ne pas lier les embrayages")
        parser.add_argument("--dry-run", action="store_true", help="Simulation : tout est annulé à la fin")

    def handle(self, *args, **opts):
        if opts["all"]:
            tenants = list(Societe.objects.exclude(schema_name=get_public_schema_name()))
        elif opts["tenants"]:
            tenants = []
            for s in opts["tenants"]:
                try:
                    tenants.append(Societe.objects.get(schema_name=s))
                except Societe.DoesNotExist:
                    raise CommandError(f"Tenant '{s}' introuvable")
        else:
            raise CommandError("Préciser --tenant <schema> ou --all")

        filtre = {m.casefold() for m in opts["marques"]}
        marques = [m for m in MARQUES if not filtre or m.casefold() in filtre]
        modeles = {m: L for m, L in MODELES.items() if not filtre or m.casefold() in filtre}

        for tenant in tenants:
            with tenant_context(tenant):
                with connection.cursor() as c:
                    colonnes = {col.name for col in connection.introspection.get_table_description(
                        c, VoitureModele._meta.db_table)}
                if not {"generation", "phase"} <= colonnes:
                    raise CommandError(
                        f"[{tenant.schema_name}] migration 0014 non appliquée (colonnes generation/phase absentes). "
                        "Lancer d'abord : python manage.py migrate_schemas"
                    )
                try:
                    with transaction.atomic():
                        stats = self._peupler(tenant, marques, modeles, not opts["sans_moteurs"],
                                              not opts["sans_boites"], not opts["sans_embrayages"])
                        if opts["dry_run"]:
                            raise _DryRun(stats)
                except _DryRun as d:
                    stats = d.stats
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] marques +{stats['marques']} | modèles +{stats['crees']} "
                f"/ maj {stats['maj']} | liens moteurs +{stats['liens']} | liens boîtes +{stats['liens_boites']} "
                f"(-{stats['liens_boites_retires']} obsolètes) | liens boîtes↔moteurs +{stats['liens_boites_moteurs']} "
                f"| liens embrayages +{stats['liens_embrayages']} −{stats.get('liens_embrayages_retires', 0)} "
                f"| erreurs {stats['erreurs']}"
            ))
            if stats["moteurs_absents"]:
                self.stdout.write(self.style.WARNING(
                    f"  Moteurs introuvables (lancer create_moteur ?) : {', '.join(sorted(stats['moteurs_absents']))}"
                ))
            if stats["embrayages_absents"]:
                absents = sorted(stats["embrayages_absents"])
                self.stdout.write(self.style.WARNING(
                    f"  Embrayages introuvables (lancer create_embrayage ?) : {len(absents)} — "
                    f"{', '.join(absents[:10])}{' …' if len(absents) > 10 else ''}"
                ))
            if stats["boites_absentes"]:
                absentes = sorted(stats["boites_absentes"])
                self.stdout.write(self.style.WARNING(
                    f"  Boîtes introuvables (lancer create_boite_vitesse ?) : {len(absentes)} — "
                    f"{', '.join(absentes[:20])}{' …' if len(absentes) > 20 else ''}"
                ))

    def _peupler(self, tenant, marques, modeles, lier_moteurs, lier_boites=True, lier_embrayages=True):
        st = {"marques": 0, "crees": 0, "maj": 0, "liens": 0, "erreurs": 0, "moteurs_absents": set(),
              "liens_boites": 0, "liens_boites_retires": 0, "liens_boites_moteurs": 0, "boites_absentes": set(), "liens_embrayages": 0, "liens_embrayages_retires": 0, "embrayages_absents": set()}
        boites = self._index_boites() if lier_boites else None
        embs = self._index_embrayages() if lier_embrayages else None

        # 1) Marques
        cache_marques = {}
        for nom in sorted(set(marques) | set(modeles)):
            obj = VoitureMarque.objects.filter(nom_marque__iexact=nom, societe=tenant).first()
            if obj is None:
                obj = VoitureMarque.objects.create(nom_marque=nom, societe=tenant)
                st["marques"] += 1
            cache_marques[nom] = obj

        # 2) Modèles
        barre = Progression(sum(len(L) for L in modeles.values()), f"[{tenant.schema_name}] modèles")
        for nom_marque, liste in modeles.items():
            marque = cache_marques[nom_marque]
            for d in liste:
                try:
                    with transaction.atomic():
                        obj = self._modele(tenant, marque, d, st, lier_moteurs)
                        if boites is not None:
                            self._lier_boites(boites, nom_marque, d, obj, st)
                        if embs is not None and obj is not None:
                            self._lier_embrayages(embs, nom_marque, d, obj, st)
                except (ValidationError, IntegrityError) as e:
                    st["erreurs"] += 1
                    barre.message(self.style.ERROR(f"  {nom_marque} {d.get('modele')} {d.get('variante') or ''} : {e}"))
                barre.avancer()
        barre.terminer()
        if boites is not None and boites["nouveaux"]:
            Lien = VoitureBoite.voitures_modeles.through
            Lien.objects.bulk_create(
                [Lien(voitureboite_id=b, voituremodele_id=m) for b, m in boites["nouveaux"]],
                batch_size=2000, ignore_conflicts=True)
        if boites is not None and boites["obsoletes"]:
            Lien = VoitureBoite.voitures_modeles.through
            par_boite = {}
            for b, m in boites["obsoletes"]:
                par_boite.setdefault(b, []).append(m)
            for b, mods in par_boite.items():
                Lien.objects.filter(voitureboite_id=b, voituremodele_id__in=mods).delete()
            st["liens_boites_retires"] = len(boites["obsoletes"])
        if boites is not None:
            # boîte ↔ moteur, d'après les modèles (moteurs et boîtes de chaque ligne)
            from voiture.voiture_boite.liens import lier_boites_moteurs
            st["liens_boites_moteurs"] = lier_boites_moteurs()
        if embs is not None and embs["nouveaux"]:
            Lien = VoitureEmbrayage.voitures_modeles.through
            Lien.objects.bulk_create(
                [Lien(voitureembrayage_id=e, voituremodele_id=m) for e, m in embs["nouveaux"]],
                batch_size=2000, ignore_conflicts=True)
        if embs is not None and embs["obsoletes"]:
            Lien = VoitureEmbrayage.voitures_modeles.through
            par_emb = {}
            for e, m in embs["obsoletes"]:
                par_emb.setdefault(e, []).append(m)
            for e, mods in par_emb.items():
                Lien.objects.filter(voitureembrayage_id=e, voituremodele_id__in=mods).delete()
            st["liens_embrayages_retires"] = len(embs["obsoletes"])
        return st

    @staticmethod
    def _index_embrayages():
        """Embrayages « catalogue » (non liés à un exemplaire) + liens modèle → embrayage existants."""
        index = {}
        for e in (VoitureEmbrayage.objects.filter(voitures_exemplaires__isnull=True, nom_du_type__isnull=False)
                  .order_by("-date_creation").only("pk", "constructeur", "nom_du_type")):
            index[((e.constructeur or "").casefold(), (e.nom_du_type or "").casefold())] = e.pk
        Lien = VoitureEmbrayage.voitures_modeles.through
        existants = set(Lien.objects.values_list("voitureembrayage_id", "voituremodele_id"))
        # embrayages produits par le référentiel : seuls leurs liens sont recalculés (les fiches saisies restent)
        from voiture.voiture_embrayage.data.embrayages_auto import noms_referentiel
        referentiel = {pk for cle, pk in index.items() if cle in noms_referentiel()}
        return {"index": index, "existants": existants, "nouveaux": [], "obsoletes": [], "referentiel": referentiel}

    @staticmethod
    def _lier_embrayages(embs, nom_marque, d, obj, st):
        voulus = set()
        for constructeur, nom in embrayages_de(nom_marque, d):
            pk = embs["index"].get((constructeur.casefold(), nom.casefold()))
            if pk is None:
                st["embrayages_absents"].add(f"{constructeur} {nom}")
                continue
            voulus.add(pk)
            if (pk, obj.pk) not in embs["existants"]:
                embs["existants"].add((pk, obj.pk))
                embs["nouveaux"].append((pk, obj.pk))
                st["liens_embrayages"] += 1
        if voulus:   # retire les embrayages du référentiel qui ne correspondent plus à cette ligne
            for pk in embs.get("referentiel", set()) - voulus:
                if (pk, obj.pk) in embs["existants"]:
                    embs["existants"].discard((pk, obj.pk))
                    embs["obsoletes"].append((pk, obj.pk))

    @staticmethod
    def _index_boites():
        """Boîtes « catalogue » (non liées à un exemplaire) du tenant + liens modèle → boîte existants.
        « referentiel » : boîtes produites par le référentiel (génériques et références réelles), dont les liens
        devenus obsolètes sont retirés (ex. « BVA 8 rapports » remplacée par « ZF 8HP »)."""
        from voiture.voiture_boite.data.boites_auto import noms_referentiel
        noms = noms_referentiel()
        index, referentiel = {}, set()
        for b in (VoitureBoite.objects.filter(voitures_exemplaires__isnull=True)
                  .order_by("-date_creation").only("pk", "fabricant", "nom_du_type")):
            cle = ((b.fabricant or "").casefold(), (b.nom_du_type or "").casefold())
            index[cle] = b.pk  # le plus ancien gagne
            if cle in noms:
                referentiel.add(b.pk)
        Lien = VoitureBoite.voitures_modeles.through
        existants = set(Lien.objects.values_list("voitureboite_id", "voituremodele_id"))
        return {"index": index, "existants": existants, "nouveaux": [], "referentiel": referentiel,
                "obsoletes": []}

    @staticmethod
    def _lier_boites(boites, nom_marque, d, obj, st):
        if obj is None:
            return
        voulues = set()
        for fabricant, nom in boites_de(nom_marque, d):
            pk = boites["index"].get((fabricant.casefold(), nom.casefold()))
            if pk is None:
                st["boites_absentes"].add(f"{fabricant} {nom}")
                continue
            voulues.add(pk)
            if (pk, obj.pk) not in boites["existants"]:
                boites["existants"].add((pk, obj.pk))
                boites["nouveaux"].append((pk, obj.pk))
                st["liens_boites"] += 1
        if voulues:   # retire les boîtes du référentiel qui ne correspondent plus à cette ligne
            for pk in boites["referentiel"] - voulues:
                if (pk, obj.pk) in boites["existants"]:
                    boites["existants"].discard((pk, obj.pk))
                    boites["obsoletes"].append((pk, obj.pk))

    def _modele(self, tenant, marque, d, st, lier_moteurs):
        qs = VoitureModele.objects.filter(voiture_marque=marque, nom_modele__iexact=d["modele"])
        for cle, champ in (("generation", "generation"), ("phase", "phase"), ("variante", "nom_variante")):
            qs = qs.filter(_filtre_texte(champ, d.get(cle)))
        obj = qs.first()

        valeurs = {champ: d[cle] for cle, champ in CHAMPS.items() if d.get(cle) is not None}
        # Taux de CO2 (g/km) et norme (WLTP / NEDC) : voiture_modele/data/co2.py
        co2 = co2_variante(marque.nom_marque, d)
        if co2 is not None:
            valeurs["co2_g_km"], valeurs["co2_norme"] = co2
        # Poids (kg) : voiture_modele/data/poids.py
        poids = poids_variante(marque.nom_marque, d)
        if poids is not None:
            valeurs["poids_kg"] = poids
        if obj is None:
            obj = VoitureModele(
                voiture_marque=marque, societe=tenant, nom_modele=d["modele"],
                generation=d.get("generation"), phase=d.get("phase"), nom_variante=d.get("variante"),
                **{**DEFAUTS_CREATION, **valeurs},
            )
            obj.save()
            st["crees"] += 1
        else:
            change = [c for c, v in valeurs.items() if getattr(obj, c) != v]
            if change:
                for c in change:
                    setattr(obj, c, valeurs[c])
                obj.save()
                st["maj"] += 1

        if lier_moteurs:
            for motoriste, code in d.get("moteurs", []):
                tous = MoteurVoiture.objects.filter(motoriste__iexact=motoriste, code_moteur__iexact=code)
                # priorité au moteur « catalogue » (non lié à un exemplaire)
                moteur = (tous.filter(voitures_exemplaires__isnull=True).order_by("date_creation").first()
                          or tous.order_by("date_creation").first())
                if moteur is None:
                    st["moteurs_absents"].add(f"{motoriste} {code}")
                    continue
                if not moteur.voitures_modeles.filter(pk=obj.pk).exists():
                    moteur.voitures_modeles.add(obj)
                    st["liens"] += 1
        return obj


class _DryRun(Exception):
    def __init__(self, stats):
        self.stats = stats
