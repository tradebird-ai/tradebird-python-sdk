from enum import StrEnum


class CodingAuthStatusState(StrEnum):
    CONNECTED = "connected"
    EXPIRED = "expired"
    FAILED = "failed"
    STARTING = "starting"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
