from enum import StrEnum


class PendingRequestType0Kind(StrEnum):
    QUESTION = "question"

    def __str__(self) -> str:
        return str(self.value)
