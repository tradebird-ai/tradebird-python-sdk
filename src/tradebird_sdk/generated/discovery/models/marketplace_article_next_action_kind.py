from enum import StrEnum


class MarketplaceArticleNextActionKind(StrEnum):
    ASK_BUYER_AGENT = "ask_buyer_agent"
    EXPLORE_MARKETPLACE = "explore_marketplace"

    def __str__(self) -> str:
        return str(self.value)
