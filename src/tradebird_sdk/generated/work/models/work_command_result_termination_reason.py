from enum import StrEnum


class WorkCommandResultTerminationReason(StrEnum):
    STOPPED = "stopped"
    TIMED_OUT = "timed_out"

    def __str__(self) -> str:
        return str(self.value)
