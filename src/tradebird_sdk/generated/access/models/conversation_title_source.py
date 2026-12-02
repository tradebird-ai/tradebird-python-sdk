from enum import StrEnum


class ConversationTitleSource(StrEnum):
    AGENT = "agent"
    SYSTEM = "system"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
