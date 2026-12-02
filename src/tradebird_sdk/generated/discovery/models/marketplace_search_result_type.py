from enum import StrEnum


class MarketplaceSearchResultType(StrEnum):
    ARTICLE = "article"
    CATEGORY = "category"
    COMPANY = "company"
    MARKET_MAP = "market_map"
    PRODUCT = "product"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
