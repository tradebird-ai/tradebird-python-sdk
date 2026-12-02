from enum import StrEnum


class ProductSearchCondition(StrEnum):
    NEW = "new"
    REFURBISHED = "refurbished"
    USED = "used"

    def __str__(self) -> str:
        return str(self.value)
