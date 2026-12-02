from enum import StrEnum


class CodingQuestionAnswerStatus(StrEnum):
    ANSWERED = "answered"
    SKIPPED = "skipped"
    UNANSWERED = "unanswered"

    def __str__(self) -> str:
        return str(self.value)
