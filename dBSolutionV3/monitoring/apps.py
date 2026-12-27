from django.apps import AppConfig


class MonitoringConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "monitoring"
    verbose_name = "Monitoring serveur"

    def ready(self):
        # Alertes du référentiel (créations des tenants) pour les administrateurs de la plateforme
        from . import alertes_referentiel
        alertes_referentiel.brancher()
