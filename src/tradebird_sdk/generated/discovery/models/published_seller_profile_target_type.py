from enum import StrEnum


class PublishedSellerProfileTargetType(StrEnum):
    PRODUCT = "product"
    PRODUCT_GROUP = "product_group"
    PROFILE = "profile"
    SERVICE = "service"
    VARIANT = "variant"

    def __str__(self) -> str:
        return str(self.value)
