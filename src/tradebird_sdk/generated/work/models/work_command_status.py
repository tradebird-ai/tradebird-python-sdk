from enum import StrEnum


class WorkCommandStatus(StrEnum):
    COMPLETED = "completed"
    INTERRUPTED = "interrupted"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
