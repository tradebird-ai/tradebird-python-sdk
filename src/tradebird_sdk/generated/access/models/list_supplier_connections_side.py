from enum import StrEnum


class ListSupplierConnectionsSide(StrEnum):
    BUYER = "buyer"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)
