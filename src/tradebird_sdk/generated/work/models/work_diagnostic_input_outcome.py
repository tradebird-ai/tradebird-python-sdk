from enum import StrEnum


class WorkDiagnosticInputOutcome(StrEnum):
    CANCELLED = "cancelled"
    ERROR = "error"
    SUCCESS = "success"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
