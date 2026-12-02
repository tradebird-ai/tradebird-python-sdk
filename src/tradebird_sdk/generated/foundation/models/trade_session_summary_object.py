from enum import StrEnum


class TradeSessionSummaryObject(StrEnum):
    TRADE_SESSION_SUMMARY = "trade_session_summary"

    def __str__(self) -> str:
        return str(self.value)
