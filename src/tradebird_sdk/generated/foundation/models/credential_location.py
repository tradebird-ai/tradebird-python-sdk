from enum import StrEnum


class CredentialLocation(StrEnum):
    CUSTOMER = "customer"
    MANAGED = "managed"

    def __str__(self) -> str:
        return str(self.value)
