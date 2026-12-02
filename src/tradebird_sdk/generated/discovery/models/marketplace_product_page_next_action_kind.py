from enum import StrEnum


class MarketplaceProductPageNextActionKind(StrEnum):
    ASK_SELLER = "ask_seller"
    OPEN_SELLER_PROFILE = "open_seller_profile"

    def __str__(self) -> str:
        return str(self.value)
