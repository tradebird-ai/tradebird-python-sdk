from enum import StrEnum


class ProductSearchLinkKind(StrEnum):
    GOOGLE = "google"
    MERCHANT = "merchant"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
