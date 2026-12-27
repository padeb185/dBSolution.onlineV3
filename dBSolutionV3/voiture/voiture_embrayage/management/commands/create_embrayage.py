"""
Crée / met à jour le référentiel des embrayages pour un ou plusieurs tenants, comme create_moteur
et create_boite_vitesse.

Données : voiture/voiture_embrayage/data/embrayages_auto.py — embrayages déduits des véhicules de
populate_voitures (boîte attribuée + couple / carburant / année du moteur).
Chaque embrayage est lié aux boîtes de vitesses avec lesquelles il fonctionne (les boîtes doivent
exister : lancer create_boite_vitesse avant).

Exemples :
    python manage.py create_embrayage --all
    python manage.py create_embrayage --tenant carscosts --dry-run
    python manage.py create_embrayage --tenant campus --constructeur Porsche

Doublons : avant la mise à jour, les embrayages du référentiel de même constructeur et même nom de type (casse
et espaces ignorés) sont fusionnés ; le plus ancien est gardé et reprend tous les liens (voiture/doublons.py).

Ensuite : python manage.py populate_voitures --all  (pour créer les liens modèle → embrayage)
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from maintenance.choices import FabricantEmbrayage
from societe.models import Societe
from voiture.progression import Progression
from voiture.voiture_boite.models import VoitureBoite
from voiture.voiture_embrayage.data.embrayages_auto import EMBRAYAGES_AUTO
from voiture.voiture_embrayage.models import (
    TypeButeeDEmbrayage, TypeEmbrayage, TypeLubrification, TypePlateauPression, TypeVolantMoteur,
    VoitureEmbrayage,
)

SPECS = ["type_embrayage", "type_lubrification", "volant_moteur", "plateau_pression", "butee_embrayage",
         "diametre_mm", "intervalle_remplacement_km", "remarques"]
CHOIX = {
    "type_embrayage": set(TypeEmbrayage.values),
    "type_lubrification": set(TypeLubrification.values),
    "volant_moteur": set(TypeVolantMoteur.values),
    "plateau_pression": set(TypePlateauPression.values),
    "butee_embrayage": set(TypeButeeDEmbrayage.values),
}
ALIAS_FABRICANT = {"mercedes-amg": "MERCEDES", "amg": "MERCEDES", "brabus": "MERCEDES", "maybach": "MERCEDES",
                   "audi rs": "AUDI", "audi s": "AUDI", "bmw m": "BMW", "alpina": "BMW", "lexus f": "LEXUS",
                   "toyota gr": "TOYOTA", "toyota usa": "TOYOTA", "honda type r": "HONDA", "honda s2000": "HONDA",
                   "hyundai n": "HYUNDAI", "kia gt": "KIA", "subaru sti": "SUBARU", "nissan nismo": "NISMO",
                   "opel opc": "OPEL", "vauxhall": "OPEL", "lancia hf": "LANCIA", "range rover": "LAND_ROVER",
                   "renault rs": "RENAULT", "peugeot sport": "PEUGEOT", "citroën sport": "CITROEN",
                   "ford usa": "FORD", "mitsubishi evo": "MITSUBISHI", "mazda speed": "MAZDA",
                   "jaguar r": "JAGUAR"}


def fabricant_pour(constructeur):
    """Pièce d'origine du constructeur si elle figure dans la liste des fabricants, sinon « Constructeur OEM »."""
    c = (constructeur or "").casefold()
    if c in ALIAS_FABRICANT:
        return ALIAS_FABRICANT[c]
    for valeur, libelle in FabricantEmbrayage.choices:
        lib = str(libelle).casefold()
        if lib.endswith(" original") and lib[:-len(" original")] in (c, c.replace("-benz", "")):
            return valeur
    return FabricantEmbrayage.OEM


class _DryRun(Exception):
    pass


class Command(BaseCommand):
    help = "Crée ou met à jour les embrayages du référentiel (et leurs liens vers les boîtes) pour un ou plusieurs tenants."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", action="append", dest="tenants", default=[])
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--constructeur", action="append", dest="constructeurs", default=[],
                            help="Limiter à une ou plusieurs marques de véhicules")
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

        filtre = {c.casefold() for c in opts["constructeurs"]}
        donnees = {c: L for c, L in EMBRAYAGES_AUTO.items() if not filtre or c.casefold() in filtre}
        total = sum(len(L) for L in donnees.values())

        for tenant in tenants:
            st = {"crees": 0, "maj": 0, "liens": 0, "boites_absentes": set(), "doublons": 0}
            with tenant_context(tenant):
                barre = Progression(total, f"[{tenant.schema_name}] embrayages")
                try:
                    with transaction.atomic():
                        from voiture.doublons import normaliser, supprimer_doublons
                        st["doublons"] = supprimer_doublons(
                            VoitureEmbrayage.objects.filter(voitures_exemplaires__isnull=True).distinct(),
                            lambda e: normaliser(e.constructeur, e.nom_du_type))
                        self._peupler(tenant, donnees, st, barre)
                        barre.terminer()
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING("Simulation : aucune modification enregistrée."))
            self.stdout.write(self.style.SUCCESS(
                f"[{tenant.schema_name}] embrayages +{st['crees']} | maj {st['maj']} | liens boîtes +{st['liens']} −{st.get('liens_retires', 0)} | doublons supprimés {st['doublons']}"
            ))
            if st["boites_absentes"]:
                absentes = sorted(st["boites_absentes"])
                self.stdout.write(self.style.WARNING(
                    f"  Boîtes introuvables (lancer create_boite_vitesse ?) : {len(absentes)} — "
                    f"{', '.join(absentes[:15])}{' …' if len(absentes) > 15 else ''}"
                ))

    def _peupler(self, tenant, donnees, st, barre=None):
        index_boites = {}
        for b in (VoitureBoite.objects.filter(voitures_exemplaires__isnull=True)
                  .order_by("-date_creation").only("pk", "fabricant", "nom_du_type")):
            index_boites[((b.fabricant or "").casefold(), (b.nom_du_type or "").casefold())] = b.pk
        Lien = VoitureEmbrayage.boites.through
        existants = set(Lien.objects.values_list("voitureembrayage_id", "voitureboite_id"))
        nouveaux = []
        # boîtes produites par le référentiel : seuls ces liens embrayage → boîte sont recalculés
        from voiture.voiture_boite.data.boites_auto import noms_referentiel
        boites_ref = {pk for cle, pk in index_boites.items() if cle in noms_referentiel()}
        obsoletes = []

        for constructeur, liste in donnees.items():
            fabricant = fabricant_pour(constructeur)
            for d in liste:
                specs = {k: d.get(k) for k in SPECS}
                for champ, valides in CHOIX.items():
                    if specs[champ] not in valides:
                        specs[champ] = "CHOISIR"
                catalogue = (VoitureEmbrayage.objects
                             .filter(constructeur__iexact=constructeur, nom_du_type__iexact=d["nom_du_type"],
                                     voitures_exemplaires__isnull=True)
                             .order_by("date_creation").first())
                if catalogue is None:
                    catalogue = VoitureEmbrayage.objects.create(
                        societe=tenant, constructeur=constructeur, nom_du_type=d["nom_du_type"],
                        fabricant=fabricant, numero_embrayage=1, **specs)
                    st["crees"] += 1
                else:
                    diff = {k: v for k, v in specs.items() if getattr(catalogue, k) != v and v is not None}
                    if catalogue.remarques:          # remarques saisies au garage conservées
                        diff.pop("remarques", None)
                    if catalogue.fabricant in ("", None, "CHOISIR"):
                        diff["fabricant"] = fabricant
                    if diff:
                        VoitureEmbrayage.objects.filter(pk=catalogue.pk).update(**diff)
                        st["maj"] += 1

                voulues = set()
                for fab_boite, nom_boite in d.get("boites", []):
                    pk = index_boites.get((fab_boite.casefold(), nom_boite.casefold()))
                    if pk is None:
                        st["boites_absentes"].add(f"{fab_boite} {nom_boite}")
                        continue
                    voulues.add(pk)
                    if (catalogue.pk, pk) not in existants:
                        existants.add((catalogue.pk, pk))
                        nouveaux.append(Lien(voitureembrayage_id=catalogue.pk, voitureboite_id=pk))
                        st["liens"] += 1
                if voulues:   # ex. embrayage à sec lié par erreur à une boîte automatique : lien retiré
                    obsoletes.extend((catalogue.pk, b) for b in boites_ref - voulues if (catalogue.pk, b) in existants)
                if barre:
                    barre.avancer()

        Lien.objects.bulk_create(nouveaux, batch_size=2000, ignore_conflicts=True)
        for e, b in obsoletes:
            Lien.objects.filter(voitureembrayage_id=e, voitureboite_id=b).delete()
        st["liens_retires"] = len(obsoletes)
