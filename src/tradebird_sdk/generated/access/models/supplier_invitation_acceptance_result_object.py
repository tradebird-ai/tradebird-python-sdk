from enum import StrEnum


class SupplierInvitationAcceptanceResultObject(StrEnum):
    INVITATION_ACCEPTANCE = "invitation_acceptance"

    def __str__(self) -> str:
        return str(self.value)
