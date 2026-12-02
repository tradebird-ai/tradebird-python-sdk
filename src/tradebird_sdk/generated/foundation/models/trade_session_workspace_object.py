from enum import StrEnum


class TradeSessionWorkspaceObject(StrEnum):
    TRADE_SESSION_WORKSPACE = "trade_session_workspace"

    def __str__(self) -> str:
        return str(self.value)
