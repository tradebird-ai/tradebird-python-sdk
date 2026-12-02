from enum import StrEnum


class SessionMessageQueryLayer(StrEnum):
    ALL = "all"
    PRIVATE = "private"
    SHARED = "shared"

    def __str__(self) -> str:
        return str(self.value)
