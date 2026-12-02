from enum import StrEnum


class IngestionBatchStatus(StrEnum):
    COMPLETED = "completed"
    COMPLETED_WITH_ERRORS = "completed_with_errors"
    PROCESSING = "processing"

    def __str__(self) -> str:
        return str(self.value)
