from enum import StrEnum


class SupplierInvitationObject(StrEnum):
    INVITATION = "invitation"

    def __str__(self) -> str:
        return str(self.value)
