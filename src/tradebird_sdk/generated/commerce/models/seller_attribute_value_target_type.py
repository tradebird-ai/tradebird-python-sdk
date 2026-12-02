from enum import StrEnum


class SellerAttributeValueTargetType(StrEnum):
    PRODUCT = "product"
    PRODUCT_GROUP = "product_group"
    SERVICE = "service"
    VARIANT = "variant"

    def __str__(self) -> str:
        return str(self.value)
