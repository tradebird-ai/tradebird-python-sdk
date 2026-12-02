from enum import StrEnum


class SessionPrivateChatSummaryObject(StrEnum):
    SESSION_PRIVATE_CHAT = "session_private_chat"

    def __str__(self) -> str:
        return str(self.value)
