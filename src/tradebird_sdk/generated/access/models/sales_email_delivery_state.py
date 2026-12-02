from enum import StrEnum


class SalesEmailDeliveryState(StrEnum):
    ACCEPTED = "accepted"
    FAILED = "failed"
    QUEUED = "queued"
    SENDING = "sending"
    SKIPPED = "skipped"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
