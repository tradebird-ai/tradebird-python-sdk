from enum import StrEnum


class SupplierWebsiteCorners(StrEnum):
    ROUND = "round"
    SOFT = "soft"
    SQUARE = "square"

    def __str__(self) -> str:
        return str(self.value)
