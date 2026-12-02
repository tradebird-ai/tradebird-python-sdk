from enum import StrEnum


class AgentProjectOperationImageState(StrEnum):
    FAILED = "failed"
    PREPARING = "preparing"
    QUEUED = "queued"
    READY = "ready"
    UPLOADING = "uploading"

    def __str__(self) -> str:
        return str(self.value)
