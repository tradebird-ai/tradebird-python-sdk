from enum import StrEnum


class SetupReconnectMethod(StrEnum):
    API_KEY = "api_key"
    CUSTOM_CREDENTIAL = "custom_credential"
    OAUTH = "oauth"

    def __str__(self) -> str:
        return str(self.value)
