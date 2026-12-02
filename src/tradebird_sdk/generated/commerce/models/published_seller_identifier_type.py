from enum import StrEnum


class PublishedSellerIdentifierType(StrEnum):
    GTIN = "gtin"
    MPN = "mpn"
    SELLER = "seller"
    SKU = "sku"

    def __str__(self) -> str:
        return str(self.value)
