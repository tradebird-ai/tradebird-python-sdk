from enum import StrEnum


class NetworkConversationMessageRole(StrEnum):
    AGENT = "agent"
    BUYER = "buyer"

    def __str__(self) -> str:
        return str(self.value)
