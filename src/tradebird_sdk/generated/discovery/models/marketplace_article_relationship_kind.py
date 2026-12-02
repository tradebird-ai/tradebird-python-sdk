from enum import StrEnum


class MarketplaceArticleRelationshipKind(StrEnum):
    ARTICLE = "article"
    COMPANY = "company"
    MARKET_MAP = "market_map"
    PRODUCT = "product"
    PRODUCT_CATEGORY = "product_category"
    SERVICE = "service"
    SERVICE_CATEGORY = "service_category"

    def __str__(self) -> str:
        return str(self.value)
