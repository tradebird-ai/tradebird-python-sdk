from enum import StrEnum


class TradeSessionObject(StrEnum):
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
