from enum import StrEnum


class SellerProfileTargetType(StrEnum):
    PRODUCT = "product"
    PRODUCT_GROUP = "product_group"
    PROFILE = "profile"
    SERVICE = "service"
    VARIANT = "variant"

    def __str__(self) -> str:
        return str(self.value)
