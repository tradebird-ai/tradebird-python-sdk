from enum import StrEnum


class SessionMessageObject(StrEnum):
    SESSION_MESSAGE = "session_message"

    def __str__(self) -> str:
        return str(self.value)
