from enum import StrEnum


class PublishedSellerProofRelatedTargetType(StrEnum):
    PRODUCT = "product"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
