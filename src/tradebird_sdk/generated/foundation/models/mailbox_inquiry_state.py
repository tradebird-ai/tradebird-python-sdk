from enum import StrEnum


class MailboxInquiryState(StrEnum):
    ATTENTION = "attention"
    DRAFT_READY = "draft_ready"
    HANDLED = "handled"
    IGNORED = "ignored"
    PENDING = "pending"
    PREPARING = "preparing"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
