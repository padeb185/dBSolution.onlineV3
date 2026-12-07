"""
Fusionne une marque dans une autre (sous-marque → marque mère, doublon → marque de référence), dans les tenants choisis.

Pour chaque modèle de la marque source :
  - s'il a un équivalent dans la marque cible (correspondance donnée, sinon même nom de modèle, génération, phase et
    variante, casse ignorée), tout ce qui le référence (véhicules, recharges, pièces, garages…) est réaffecté à
    l'équivalent, puis le modèle source est supprimé ;
  - sinon il est déplacé tel quel dans la marque cible (aligner_referentiel le signalera s'il n'est pas au référentiel).
Ce qui référence la marque elle-même (favoris compris) passe à la marque cible, puis la marque source, désormais
sans modèle, est supprimée.

Avec une source égale à la cible, seuls les modèles cités dans les correspondances sont réaffectés (ex. anciens
modèles sans date → génération datée du référentiel) ; les autres ne bougent pas.

Correspondance : « Ancien nom=Nouveau nom|Génération|Variante » (génération et variante facultatives) ; sans variante,
la première phase / variante du référentiel est retenue (ordre chronologique). Des correspondances par défaut
existent pour AMG → Mercedes-AMG et pour les anciens modèles Mercedes-AMG sans date.

À lancer APRÈS create_moteur et populate_voitures (les modèles cibles doivent exister) :
    python manage.py fusionner_marque --source AMG --cible Mercedes-AMG --all --dry-run
    python manage.py fusionner_marque --source AMG --cible Mercedes-AMG --all
    python manage.py fusionner_marque --source Mercedes-AMG --cible Mercedes-AMG --all
    python manage.py fusionner_marque --source X --cible Y --tenant demo --correspondance "C36=C 36|W202"
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import IntegrityError, transaction
from django_tenants.utils import get_public_schema_name, tenant_context

from societe.models import Societe
from voiture.voiture_marque.models import MarqueFavorite, VoitureMarque
from voiture.voiture_modele.models import VoitureModele

# (source, cible) → {ancien nom de modèle : (nouveau nom, génération, variante)}
CORRESPONDANCES = {
    ("amg", "mercedes-amg"): {
        "C 36 AMG": ("C 36", "W202", None),
        "CLK GTR": ("CLK GTR", "C297", None),
        "E 60 AMG": ("E 60", "W124", None),
        "GT": ("GT", "C190", None),
        "GT Black Series": ("GT", "C190", "GT Black Series 730"),
        "Hammer": ("Hammer", "W124", None),
        "ONE": ("ONE", "C298", None),
        "SLS AMG": ("SLS", "C197", None),
    },
    # Anciens modèles Mercedes-AMG sans date : seuls ceux qui n'ont qu'une génération possible.
    # Les autres (C63, E55, E63, GLC 63, GLE 63, S63, SL55, SL63, SLK55…) restent à réaffecter à la main.
    ("mercedes-amg", "mercedes-amg"): {
        "AMG ONE": ("ONE", "C298", None),
        "C36": ("C 36", "W202", None),
        "C55": ("C 55", "W203", None),
        "CLK63": ("CLK 63", "C209", None),
        "E36": ("E 36", "W124", None),
        "SL60": ("SL 60", "R129", None),
        "GT Black Series": ("GT", "C190", "GT Black Series 730"),
        "GT C": ("GT", "C190", "GT C 557"),
        "GT R": ("GT", "C190", "GT R 585"),
    },
}


class _DryRun(Exception):
    pass


class _Conflit(Exception):
    pass


def _t(valeur):
    return (valeur or "").strip().casefold()


class Command(BaseCommand):
    help = "Fusionne une marque dans une autre : modèles réaffectés ou déplacés, puis marque source supprimée."

    def add_arguments(self, parser):
        parser.add_argument("--source", required=True, help="Marque à fusionner (nom exact, casse ignorée)")
        parser.add_argument("--cible", required=True, help="Marque de référence (créée si absente)")
        parser.add_argument("--correspondance", action="append", dest="correspondances", default=[],
                            help="« Ancien=Nouveau|Génération|Variante » (répétable, complète celles par défaut)")
        parser.add_argument("--tenant", action="append", dest="tenants", default=[], help="schema_name (répétable)")
        parser.add_argument("--all", action="store_true", help="Tous les tenants (hors public)")
        parser.add_argument("--dry-run", action="store_true", help="Simulation : rien n'est modifié")

    def handle(self, *args, **opts):
        if opts["all"]:
            tenants = list(Societe.objects.exclude(schema_name=get_public_schema_name()))
        elif opts["tenants"]:
            tenants = list(Societe.objects.filter(schema_name__in=opts["tenants"]))
            if len(tenants) != len(set(opts["tenants"])):
                raise CommandError("Tenant introuvable")
        else:
            raise CommandError("Préciser --tenant <schema> ou --all")

        source, cible = opts["source"].strip(), opts["cible"].strip()
        table = {_t(k): v for k, v in CORRESPONDANCES.get((_t(source), _t(cible)), {}).items()}
        for c in opts["correspondances"]:
            ancien, sep, nouveau = c.partition("=")
            if not sep or not ancien.strip() or not nouveau.strip():
                raise CommandError(f"Correspondance illisible : {c}")
            morceaux = [m.strip() or None for m in nouveau.split("|")] + [None, None]
            table[_t(ancien)] = (morceaux[0], morceaux[1], morceaux[2])

        for tenant in tenants:
            with tenant_context(tenant):
                try:
                    with transaction.atomic():
                        self._fusionner(tenant, source, cible, table)
                        if opts["dry_run"]:
                            raise _DryRun
                except _DryRun:
                    self.stdout.write(self.style.WARNING(f"[{tenant.schema_name}] Simulation : rien n'est modifié."))
                except _Conflit as e:
                    self.stdout.write(self.style.ERROR(
                        f"[{tenant.schema_name}] fusion annulée, rien n'est modifié : conflit d'unicité – {e}"))

    # ------------------------------------------------------------------ fusion
    def _fusionner(self, tenant, source, cible, table):
        nom = tenant.schema_name
        m_source = VoitureMarque.objects.filter(nom_marque__iexact=source).first()
        if m_source is None:
            self.stdout.write(f"[{nom}] « {source} » : absente")
            return
        meme = _t(source) == _t(cible)
        m_cible = m_source if meme else VoitureMarque.objects.filter(nom_marque__iexact=cible).first()
        if m_cible is None:
            m_cible = VoitureMarque.objects.create(nom_marque=cible, societe=m_source.societe)
            self.stdout.write(f"[{nom}] marque « {cible} » créée")

        st = {"reaffectes": 0, "deplaces": 0, "sans_equivalent": []}
        for modele in list(VoitureModele.objects.filter(voiture_marque=m_source)):
            regle = table.get(_t(modele.nom_modele))
            if meme and regle is None:
                continue
            equivalent = self._equivalent(m_cible, modele, regle)
            if equivalent is not None and equivalent.pk != modele.pk:
                self._reaffecter(modele, equivalent)
                modele.delete()
                st["reaffectes"] += 1
            elif meme:
                st["sans_equivalent"].append(f"{modele} → {' '.join(x for x in regle if x)}")
            else:
                VoitureModele.objects.filter(pk=modele.pk).update(voiture_marque=m_cible)
                st["deplaces"] += 1

        if not meme:
            self._reaffecter_marque(m_source, m_cible)
            if VoitureModele.objects.filter(voiture_marque=m_source).exists():
                self.stdout.write(self.style.ERROR(f"[{nom}] « {m_source.nom_marque} » conservée : il lui reste des modèles"))
            else:
                m_source.delete()
                self.stdout.write(self.style.SUCCESS(f"[{nom}] marque « {m_source.nom_marque} » supprimée"))

        self.stdout.write(self.style.SUCCESS(
            f"[{nom}] {source} → {cible} : {st['reaffectes']} modèle(s) réaffecté(s), {st['deplaces']} déplacé(s)"))
        for ligne in st["sans_equivalent"]:
            self.stdout.write(f"   pas encore au référentiel (lancer populate_voitures) : {ligne}")

    @staticmethod
    def _equivalent(marque, modele, regle):
        qs = VoitureModele.objects.filter(voiture_marque=marque)
        if regle:
            nouveau, generation, variante = regle
            qs = qs.filter(nom_modele__iexact=nouveau)
            if generation:
                qs = qs.filter(generation__iexact=generation)
            if variante:
                qs = qs.filter(nom_variante__iexact=variante)
            return qs.order_by("annee_debut", "mois_debut", "phase", "nom_variante").first()
        cle = (_t(modele.nom_modele), _t(modele.generation), _t(modele.phase), _t(modele.nom_variante))
        for m in qs.filter(nom_modele__iexact=modele.nom_modele):
            if (_t(m.nom_modele), _t(m.generation), _t(m.phase), _t(m.nom_variante)) == cle:
                return m
        return None

    @staticmethod
    def _deplacer_liens(objet, remplacant, exclus=()):
        """Réaffecte à `remplacant` tout ce qui pointe vers `objet` (clés étrangères et tables de liaison).
        Les liens moteur / embrayage ne sont pas repris : le modèle du référentiel a déjà les siens.
        Un conflit d'unicité annule toute la fusion du tenant (rien n'est supprimé à la place)."""
        for rel in objet._meta.related_objects:
            if rel.related_model in exclus:
                continue
            label = rel.related_model._meta.label_lower
            if rel.many_to_many and ("moteur" in label or "embrayage" in label):
                continue
            if rel.many_to_many:
                through = rel.through
                champ_objet = rel.field.m2m_reverse_field_name()
                champ_autre = rel.field.m2m_field_name()
                for ligne in through.objects.filter(**{champ_objet: objet}):
                    doublon = through.objects.filter(**{champ_objet: remplacant,
                                                        champ_autre: getattr(ligne, f"{champ_autre}_id")}).exists()
                    if doublon:
                        ligne.delete()
                    else:
                        through.objects.filter(pk=ligne.pk).update(**{champ_objet: remplacant})
            elif rel.one_to_many or rel.one_to_one:
                champ = rel.field.name
                qs = rel.related_model._base_manager.filter(**{champ: objet})
                try:
                    with transaction.atomic():
                        qs.update(**{champ: remplacant})
                except IntegrityError as e:
                    raise _Conflit(f"{rel.related_model._meta.verbose_name} : {objet} → {remplacant} ({e})")

    def _reaffecter(self, modele, equivalent):
        self._deplacer_liens(modele, equivalent)

    def _reaffecter_marque(self, m_source, m_cible):
        # Favoris : un seul par utilisateur et par marque
        for fav in MarqueFavorite.objects.filter(marque=m_source):
            if MarqueFavorite.objects.filter(societe_id=fav.societe_id, marque=m_cible).exists():
                fav.delete()
            else:
                MarqueFavorite.objects.filter(pk=fav.pk).update(marque=m_cible)
        self._deplacer_liens(m_source, m_cible, exclus=(VoitureModele, MarqueFavorite))
