from enum import StrEnum


class RunnerWorkReportKind(StrEnum):
    ACKNOWLEDGE = "acknowledge"
    CHECKPOINT = "checkpoint"
    COMPLETED = "completed"
    EVENT = "event"
    FAILED = "failed"
    QUESTION = "question"
    WAITING = "waiting"
    WAIT_PENDING = "wait_pending"

    def __str__(self) -> str:
        return str(self.value)
