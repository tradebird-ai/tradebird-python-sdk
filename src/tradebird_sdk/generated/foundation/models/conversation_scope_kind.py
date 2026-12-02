from enum import StrEnum


class ConversationScopeKind(StrEnum):
    BUYING_SPACE = "buying_space"
    GLOBAL = "global"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
