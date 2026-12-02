from enum import StrEnum


class MailboxActivationChangeAction(StrEnum):
    CATCH_UP = "catch_up"
    DISCONNECT = "disconnect"
    PAUSE = "pause"
    RESUME = "resume"
    UPDATE = "update"

    def __str__(self) -> str:
        return str(self.value)
