from enum import StrEnum


class SupplierInquiryProgress(StrEnum):
    ANSWERED = "answered"
    AWAITING_SUPPLIER_CONFIRMATION = "awaiting_supplier_confirmation"
    GENERATING = "generating"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
