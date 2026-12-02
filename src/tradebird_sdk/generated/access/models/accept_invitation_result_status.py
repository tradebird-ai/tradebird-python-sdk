from enum import StrEnum


class AcceptInvitationResultStatus(StrEnum):
    ACCEPTED = "accepted"
    ALREADY_ACCEPTED = "already_accepted"

    def __str__(self) -> str:
        return str(self.value)
