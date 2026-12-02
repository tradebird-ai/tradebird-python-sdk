from enum import StrEnum


class ReplyProposalStatus(StrEnum):
    DECLINED = "declined"
    PENDING = "pending"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
