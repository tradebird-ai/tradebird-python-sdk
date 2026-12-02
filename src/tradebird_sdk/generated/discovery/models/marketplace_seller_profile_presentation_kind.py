from enum import StrEnum


class MarketplaceSellerProfilePresentationKind(StrEnum):
    INDEPENDENT_TRADEBIRD = "independent_tradebird"
    SELLER_MANAGED = "seller_managed"

    def __str__(self) -> str:
        return str(self.value)
