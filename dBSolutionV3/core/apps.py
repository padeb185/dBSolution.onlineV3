from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Listes volumineuses : page 1 tout de suite, pages suivantes en arrière-plan
        from core.pagination_progressive import installer
        installer()
