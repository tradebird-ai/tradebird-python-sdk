from enum import StrEnum


class MailboxTargetProvider(StrEnum):
    GMAIL = "gmail"
    MICROSOFT_OUTLOOK = "microsoft_outlook"

    def __str__(self) -> str:
        return str(self.value)
