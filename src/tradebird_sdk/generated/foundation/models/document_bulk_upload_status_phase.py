from enum import StrEnum


class DocumentBulkUploadStatusPhase(StrEnum):
    ACCEPTED = "accepted"
    CANCELLED = "cancelled"
    CANCEL_REQUESTED = "cancel_requested"
    EXPIRED = "expired"
    EXPIRE_REQUESTED = "expire_requested"
    RESERVED = "reserved"

    def __str__(self) -> str:
        return str(self.value)
