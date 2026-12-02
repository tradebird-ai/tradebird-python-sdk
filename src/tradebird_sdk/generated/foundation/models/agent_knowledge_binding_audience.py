from enum import StrEnum


class AgentKnowledgeBindingAudience(StrEnum):
    BUYERS = "buyers"
    PRIVATE = "private"

    def __str__(self) -> str:
        return str(self.value)
