from enum import StrEnum


class NetworkFeedbackGroupAuthorship(StrEnum):
    AGENT = "agent"
    HUMAN = "human"

    def __str__(self) -> str:
        return str(self.value)
