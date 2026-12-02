from enum import StrEnum


class ListSupplierProductsStatus(StrEnum):
    ACTIVE = "active"
    DISCONTINUED = "discontinued"
    DRAFT = "draft"

    def __str__(self) -> str:
        return str(self.value)
