from enum import StrEnum


class KnowledgeVersionObject(StrEnum):
    KNOWLEDGE_VERSION = "knowledge_version"

    def __str__(self) -> str:
        return str(self.value)
