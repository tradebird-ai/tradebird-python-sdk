from enum import StrEnum


class MarketplaceSearchSuggestionKind(StrEnum):
    PRODUCT = "product"
    PRODUCT_CATEGORY = "product_category"
    SELLER = "seller"
    SERVICE = "service"
    SERVICE_CATEGORY = "service_category"

    def __str__(self) -> str:
        return str(self.value)
