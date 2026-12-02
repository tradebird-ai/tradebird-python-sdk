from enum import StrEnum


class AgentTrainingTopicStatus(StrEnum):
    IN_PROGRESS = "in_progress"
    NEEDS_UPDATE = "needs_update"
    NOT_RELEVANT = "not_relevant"
    SUGGESTED = "suggested"
    TRAINED = "trained"

    def __str__(self) -> str:
        return str(self.value)
