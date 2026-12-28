from django.apps import AppConfig


class AgendaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'agenda'

    def ready(self):
        # Tag du checkup piste reporté sur la maintenance planifiée de l'agenda
        from .synchro_checkup import connecter
        connecter()
