from enum import StrEnum


class SellerProductImportRunSourceFormat(StrEnum):
    CSV = "csv"

    def __str__(self) -> str:
        return str(self.value)
