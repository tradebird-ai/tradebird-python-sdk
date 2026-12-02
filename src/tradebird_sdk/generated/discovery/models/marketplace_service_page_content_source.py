from enum import StrEnum


class MarketplaceServicePageContentSource(StrEnum):
    GENERATED = "generated"
    SELLER_PUBLISHED = "seller_published"

    def __str__(self) -> str:
        return str(self.value)
