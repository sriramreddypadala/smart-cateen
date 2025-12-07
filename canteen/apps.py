from django.apps import AppConfig


class CanteenConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'canteen'
    verbose_name = 'Smart Canteen Management'

    def ready(self):
        import canteen.signals
