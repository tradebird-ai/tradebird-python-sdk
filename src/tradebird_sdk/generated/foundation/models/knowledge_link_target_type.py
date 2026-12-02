from enum import StrEnum


class KnowledgeLinkTargetType(StrEnum):
    BUYING_SPACE = "buying_space"
    CONVERSATION = "conversation"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
