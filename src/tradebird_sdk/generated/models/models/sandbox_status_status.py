from enum import StrEnum


class SandboxStatusStatus(StrEnum):
    ABSENT = "absent"
    ACTIVE = "active"
    CLOSED = "closed"

    def __str__(self) -> str:
        return str(self.value)
