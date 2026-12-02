from enum import StrEnum


class MarketplaceProductDocumentScope(StrEnum):
    PRODUCT = "product"
    VARIANT = "variant"

    def __str__(self) -> str:
        return str(self.value)
