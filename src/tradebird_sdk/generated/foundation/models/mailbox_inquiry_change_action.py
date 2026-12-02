from enum import StrEnum


class MailboxInquiryChangeAction(StrEnum):
    RETRY = "retry"
    TAKE_OVER = "take_over"

    def __str__(self) -> str:
        return str(self.value)
