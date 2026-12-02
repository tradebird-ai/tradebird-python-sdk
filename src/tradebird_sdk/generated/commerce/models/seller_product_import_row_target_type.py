from enum import StrEnum


class SellerProductImportRowTargetType(StrEnum):
    MEDIA = "media"
    PRODUCT = "product"
    PRODUCT_GROUP = "product_group"
    VALUE_0 = ""
    VARIANT = "variant"

    def __str__(self) -> str:
        return str(self.value)
