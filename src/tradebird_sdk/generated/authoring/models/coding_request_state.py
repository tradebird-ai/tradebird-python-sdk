from enum import StrEnum


class CodingRequestState(StrEnum):
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"
    QUEUED = "queued"
    RUNNING = "running"
    STOPPED = "stopped"
    STOPPING = "stopping"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
