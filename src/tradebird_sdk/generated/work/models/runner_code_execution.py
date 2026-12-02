from enum import StrEnum


class RunnerCodeExecution(StrEnum):
    MANAGED = "managed"
    PRIVATE = "private"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
