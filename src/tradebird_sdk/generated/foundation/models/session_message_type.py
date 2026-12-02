from enum import StrEnum


class SessionMessageType(StrEnum):
    ADVISOR = "advisor"
    AGENT = "agent"
    SYSTEM = "system"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
