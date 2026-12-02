from enum import StrEnum


class MarketplaceProductOfferingAttachmentKind(StrEnum):
    PRODUCT = "product"

    def __str__(self) -> str:
        return str(self.value)
