from enum import StrEnum


class SearchRequestResultTypesItem(StrEnum):
    BUYING_SPACE = "buying_space"
    CONVERSATION = "conversation"
    DOCUMENT = "document"
    KNOWLEDGE = "knowledge"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
