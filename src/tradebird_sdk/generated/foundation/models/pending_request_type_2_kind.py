from enum import StrEnum


class PendingRequestType2Kind(StrEnum):
    CONNECTION = "connection"

    def __str__(self) -> str:
        return str(self.value)
