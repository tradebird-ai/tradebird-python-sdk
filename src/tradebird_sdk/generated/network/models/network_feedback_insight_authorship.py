from enum import StrEnum


class NetworkFeedbackInsightAuthorship(StrEnum):
    AGENT = "agent"
    HUMAN = "human"

    def __str__(self) -> str:
        return str(self.value)
