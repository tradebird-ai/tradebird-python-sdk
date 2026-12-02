from enum import StrEnum


class MarketplaceSellerInteractionKind(StrEnum):
    LIVE_AGENT = "live_agent"

    def __str__(self) -> str:
        return str(self.value)
