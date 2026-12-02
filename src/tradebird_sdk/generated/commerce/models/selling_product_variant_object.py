from enum import StrEnum


class SellingProductVariantObject(StrEnum):
    SELLING_PRODUCT_VARIANT = "selling_product_variant"

    def __str__(self) -> str:
        return str(self.value)
