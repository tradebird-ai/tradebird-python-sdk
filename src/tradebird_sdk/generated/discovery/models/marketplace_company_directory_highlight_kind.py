from enum import StrEnum


class MarketplaceCompanyDirectoryHighlightKind(StrEnum):
    CATEGORY = "category"
    PRODUCT = "product"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
