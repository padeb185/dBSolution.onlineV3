from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import GarageOfficiel


@receiver(post_save, sender=GarageOfficiel, dispatch_uid="garage_officiel_vers_fournisseur")
def garage_vers_fournisseur(sender, instance, raw=False, **kwargs):
    if raw:
        return
    from .fournisseurs import synchroniser
    synchroniser(instance)
