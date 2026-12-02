from enum import StrEnum


class MarketplaceProductOfferingInputKind(StrEnum):
    PRODUCT = "product"

    def __str__(self) -> str:
        return str(self.value)
