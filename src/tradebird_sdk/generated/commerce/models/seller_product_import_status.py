from enum import StrEnum


class SellerProductImportStatus(StrEnum):
    APPLIED = "applied"
    APPLYING = "applying"
    CANCELLED = "cancelled"
    FAILED = "failed"
    PREVIEWED = "previewed"

    def __str__(self) -> str:
        return str(self.value)
