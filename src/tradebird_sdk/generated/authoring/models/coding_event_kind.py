from enum import StrEnum


class CodingEventKind(StrEnum):
    ACTIVITY = "activity"
    ANSWER = "answer"
    ASSISTANT = "assistant"
    COMMAND = "command"
    QUESTION = "question"
    SNAPSHOT = "snapshot"
    STATUS = "status"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
