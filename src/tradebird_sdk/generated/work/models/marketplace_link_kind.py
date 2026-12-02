from enum import StrEnum


class MarketplaceLinkKind(StrEnum):
    ARTICLE = "article"
    CATEGORY = "category"
    COMPANY = "company"
    MARKETPLACE_HOME = "marketplace_home"
    MARKET_MAP = "market_map"
    PRODUCT = "product"
    SEARCH = "search"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
