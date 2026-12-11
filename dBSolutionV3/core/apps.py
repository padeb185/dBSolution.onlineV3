from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Listes volumineuses : page 1 tout de suite, pages suivantes en arrière-plan
        from core.pagination_progressive import installer
        installer()
        # Photos et PDF déposés : compressés avant l'enregistrement (tous les modèles)
        from django.db.models.signals import pre_save
        from core.compression import avant_enregistrement
        pre_save.connect(avant_enregistrement, dispatch_uid="core_compression_fichiers")
