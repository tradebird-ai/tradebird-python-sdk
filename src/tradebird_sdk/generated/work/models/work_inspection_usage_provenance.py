from enum import StrEnum


class WorkInspectionUsageProvenance(StrEnum):
    REPORTED = "reported"

    def __str__(self) -> str:
        return str(self.value)
