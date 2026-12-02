from enum import StrEnum


class TradeSessionSummaryActorKind(StrEnum):
    AGENT = "agent"
    EXTERNAL_EMAIL = "external_email"
    HUMAN = "human"

    def __str__(self) -> str:
        return str(self.value)
