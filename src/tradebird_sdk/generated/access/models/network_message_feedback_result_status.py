from enum import StrEnum


class NetworkMessageFeedbackResultStatus(StrEnum):
    RETRY_FEEDBACK = "retry_feedback"
    SAVED = "saved"

    def __str__(self) -> str:
        return str(self.value)
