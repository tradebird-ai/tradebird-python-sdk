from enum import StrEnum


class KnowledgeRecordKind(StrEnum):
    AGENT_MEMORY = "agent_memory"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
