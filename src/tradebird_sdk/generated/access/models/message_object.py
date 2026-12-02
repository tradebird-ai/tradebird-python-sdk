from enum import StrEnum


class MessageObject(StrEnum):
    MESSAGE = "message"

    def __str__(self) -> str:
        return str(self.value)
