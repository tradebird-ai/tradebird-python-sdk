from enum import StrEnum


class IngestionSourceType(StrEnum):
    BULK_UPLOAD = "bulk_upload"
    ERP_SYNC = "erp_sync"
    UPLOAD = "upload"

    def __str__(self) -> str:
        return str(self.value)
