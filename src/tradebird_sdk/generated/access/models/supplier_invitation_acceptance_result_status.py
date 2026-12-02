from enum import StrEnum


class SupplierInvitationAcceptanceResultStatus(StrEnum):
    ACCEPTED = "accepted"
    ALREADY_ACCEPTED = "already_accepted"

    def __str__(self) -> str:
        return str(self.value)
