from enum import StrEnum


class AgentKnowledgeBindingMode(StrEnum):
    CORE = "core"
    FIXED = "fixed"
    FOLLOW_READY = "follow_ready"

    def __str__(self) -> str:
        return str(self.value)
