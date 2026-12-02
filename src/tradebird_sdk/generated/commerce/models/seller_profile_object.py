from enum import StrEnum


class SellerProfileObject(StrEnum):
    SELLER_PROFILE = "seller_profile"

    def __str__(self) -> str:
        return str(self.value)
