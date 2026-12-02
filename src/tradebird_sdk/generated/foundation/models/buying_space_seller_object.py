from enum import StrEnum


class BuyingSpaceSellerObject(StrEnum):
    BUYING_SPACE_SELLER = "buying_space_seller"

    def __str__(self) -> str:
        return str(self.value)
