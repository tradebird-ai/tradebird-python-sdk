from enum import StrEnum


class SellerServiceObject(StrEnum):
    SELLER_SERVICE = "seller_service"

    def __str__(self) -> str:
        return str(self.value)
