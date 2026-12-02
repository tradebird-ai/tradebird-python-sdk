from enum import StrEnum


class NetworkFeedbackViewAuthorship(StrEnum):
    AGENT = "agent"
    HUMAN = "human"

    def __str__(self) -> str:
        return str(self.value)
