from django.apps import AppConfig


class PrivacyGateConfig(AppConfig):
    name = "privacy_gate"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self) -> None:
        from privacy_gate import guard

        guard.install()  # from here on, only privacy_gate can open a connection off this PC
