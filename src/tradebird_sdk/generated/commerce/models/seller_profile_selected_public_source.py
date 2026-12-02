from enum import StrEnum


class SellerProfileSelectedPublicSource(StrEnum):
    GENERATED = "generated"
    NONE = "none"
    SELLER_PUBLISHED = "seller_published"

    def __str__(self) -> str:
        return str(self.value)
