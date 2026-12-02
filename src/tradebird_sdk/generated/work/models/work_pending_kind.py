from enum import StrEnum


class WorkPendingKind(StrEnum):
    WORK_PENDING_KIND_APPROVAL = "approval"
    WORK_PENDING_KIND_CONNECTION = "connection"
    WORK_PENDING_KIND_QUESTION = "question"

    def __str__(self) -> str:
        return str(self.value)
