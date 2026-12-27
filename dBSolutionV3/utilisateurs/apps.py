from django.apps import AppConfig


class UtilisateursConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'utilisateurs'

    def ready(self):
        # Journal automatique des actions (Dernières activités)
        from . import journal_auto
        journal_auto.brancher()
        # Listes déroulantes de pays triées par ordre alphabétique (tous les formulaires)
        from core.pays import brancher_tri_pays
        brancher_tri_pays()
