from enum import StrEnum


class InvitationKind(StrEnum):
    SELLER = "seller"
    TENANT_MEMBER = "tenant_member"

    def __str__(self) -> str:
        return str(self.value)
