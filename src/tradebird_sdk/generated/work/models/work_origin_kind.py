from enum import StrEnum


class WorkOriginKind(StrEnum):
    BUYING = "buying"
    CONVERSATION = "conversation"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
