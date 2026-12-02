from enum import StrEnum


class MarketplaceSellerProfileActionKind(StrEnum):
    ASK_SELLER = "ask_seller"
    ASK_TRADEBIRD = "ask_tradebird"
    CLAIM_PROFILE = "claim_profile"
    REQUEST_REMOVAL = "request_removal"
    VISIT_WEBSITE = "visit_website"

    def __str__(self) -> str:
        return str(self.value)
