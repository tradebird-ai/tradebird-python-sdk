from enum import StrEnum


class NetworkAccessRequirement(StrEnum):
    APPROVED = "approved"
    AUTHENTICATED = "authenticated"
    PUBLIC = "public"
    QUALIFIED = "qualified"

    def __str__(self) -> str:
        return str(self.value)
