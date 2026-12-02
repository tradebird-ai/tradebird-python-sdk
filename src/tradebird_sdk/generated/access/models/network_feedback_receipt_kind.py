from enum import StrEnum


class NetworkFeedbackReceiptKind(StrEnum):
    FEEDBACK = "feedback"
    PROBLEM_REPORT = "problem_report"

    def __str__(self) -> str:
        return str(self.value)
