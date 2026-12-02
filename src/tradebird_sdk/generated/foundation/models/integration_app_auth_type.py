from enum import StrEnum


class IntegrationAppAuthType(StrEnum):
    KEYS = "keys"
    OAUTH = "oauth"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)
