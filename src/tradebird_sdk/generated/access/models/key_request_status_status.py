from enum import StrEnum


class KeyRequestStatusStatus(StrEnum):
    CLAIMED = "claimed"
    EXPIRED = "expired"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
