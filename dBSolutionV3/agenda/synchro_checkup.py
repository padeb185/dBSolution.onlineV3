"""
Checkup piste → agenda : le tag choisi dans la fiche « Check-up piste » (VERT / JAUNE / ROUGE)
est reporté sur la maintenance planifiée correspondante de l'agenda.

Maintenance planifiée visée, pour le même véhicule et le type « Checkup piste » :
  1. celle du jour (un jour ou période qui contient aujourd'hui) ;
  2. sinon la prochaine à venir (le checkup est souvent fait avant le jour de la location) ;
  3. sinon la plus récente déjà passée et pas encore au vert.
"""
from django.db.models import Q
from django.utils import timezone


def tache_du_checkup(exemplaire_id, jour=None):
    from maintenance.models import Maintenance
    from .models import AgendaTache

    if not exemplaire_id:
        return None
    jour = jour or timezone.localdate()
    base = AgendaTache.objects.filter(voiture_exemplaire_id=exemplaire_id,
                                      type_maintenance=Maintenance.TypeMaintenance.CHECKUP_TRACK)
    return (base.filter(AgendaTache.q_du_jour(jour)).order_by("date").first()
            or base.filter(date__gt=jour).order_by("date").first()
            or base.filter(Q(date__lt=jour)).exclude(tag=Maintenance.Tag.VERT).order_by("-date").first())


def reporter_tag(sender, instance, **kwargs):
    from maintenance.models import Maintenance
    tag = getattr(instance, "tag", None)
    if tag not in Maintenance.Tag.values:
        return
    tache = tache_du_checkup(getattr(instance, "voiture_exemplaire_id", None))
    if tache and tache.tag != tag:
        type(tache).objects.filter(pk=tache.pk).update(tag=tag, updated_at=timezone.now())


def connecter():
    from django.db.models.signals import post_save
    from maintenance.checkup_track.models import CheckupTrack
    post_save.connect(reporter_tag, sender=CheckupTrack, dispatch_uid="agenda_checkup_tag")
