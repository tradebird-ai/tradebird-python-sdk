from enum import StrEnum


class SellerAttributeValueObject(StrEnum):
    SELLER_ATTRIBUTE_VALUE = "seller_attribute_value"

    def __str__(self) -> str:
        return str(self.value)
