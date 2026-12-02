from enum import StrEnum


class WorkQuestionKind(StrEnum):
    WORK_QUESTION_KIND_APPROVAL = "approval"
    WORK_QUESTION_KIND_CONNECTION = "connection"
    WORK_QUESTION_KIND_QUESTION = "question"

    def __str__(self) -> str:
        return str(self.value)
