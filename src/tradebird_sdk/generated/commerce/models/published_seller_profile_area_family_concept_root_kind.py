from enum import StrEnum


class PublishedSellerProfileAreaFamilyConceptRootKind(StrEnum):
    PRODUCT = "product"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
