from enum import StrEnum


class BuyingSpaceSellerComparisonObject(StrEnum):
    BUYING_SPACE_SELLER_COMPARISON = "buying_space_seller_comparison"

    def __str__(self) -> str:
        return str(self.value)
