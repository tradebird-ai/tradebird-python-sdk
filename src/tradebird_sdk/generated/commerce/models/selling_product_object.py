from enum import StrEnum


class SellingProductObject(StrEnum):
    SELLING_PRODUCT = "selling_product"

    def __str__(self) -> str:
        return str(self.value)
