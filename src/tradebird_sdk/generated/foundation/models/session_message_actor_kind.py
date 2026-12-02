from enum import StrEnum


class SessionMessageActorKind(StrEnum):
    EXTERNAL_SELLER = "external_seller"
    TENANT = "tenant"

    def __str__(self) -> str:
        return str(self.value)
