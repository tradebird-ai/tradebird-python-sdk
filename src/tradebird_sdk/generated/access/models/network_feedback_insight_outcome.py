from enum import StrEnum


class NetworkFeedbackInsightOutcome(StrEnum):
    ANSWERED = "answered"
    NEEDS_FOLLOW_UP = "needs_follow_up"
    NOT_A_FIT = "not_a_fit"
    UNRESOLVED = "unresolved"

    def __str__(self) -> str:
        return str(self.value)
