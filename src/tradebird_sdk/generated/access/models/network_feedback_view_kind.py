from enum import StrEnum


class NetworkFeedbackViewKind(StrEnum):
    FEEDBACK = "feedback"
    PROBLEM_REPORT = "problem_report"

    def __str__(self) -> str:
        return str(self.value)
