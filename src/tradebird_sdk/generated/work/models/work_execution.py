from enum import StrEnum


class WorkExecution(StrEnum):
    MANAGED = "managed"
    PRIVATE = "private"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
