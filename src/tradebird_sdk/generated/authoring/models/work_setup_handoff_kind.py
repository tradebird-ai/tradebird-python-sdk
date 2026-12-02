from enum import StrEnum


class WorkSetupHandoffKind(StrEnum):
    CHANNELS = "channels"
    MAILBOX = "mailbox"

    def __str__(self) -> str:
        return str(self.value)
