from enum import StrEnum


class IntegrationCredentialMethod(StrEnum):
    API_KEY = "api_key"
    CUSTOM_CREDENTIAL = "custom_credential"

    def __str__(self) -> str:
        return str(self.value)
