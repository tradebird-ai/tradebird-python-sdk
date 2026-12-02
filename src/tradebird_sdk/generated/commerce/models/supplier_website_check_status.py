from enum import StrEnum


class SupplierWebsiteCheckStatus(StrEnum):
    CHECKING = "checking"
    COMPLETED = "completed"
    INTERRUPTED = "interrupted"

    def __str__(self) -> str:
        return str(self.value)
