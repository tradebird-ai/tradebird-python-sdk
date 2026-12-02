from enum import StrEnum


class SellerProductGroupObject(StrEnum):
    SELLER_PRODUCT_GROUP = "seller_product_group"

    def __str__(self) -> str:
        return str(self.value)
