from enum import StrEnum


class ReceivedKnowledgeContentObject(StrEnum):
    SHARED_KNOWLEDGE_VERSION = "shared_knowledge_version"

    def __str__(self) -> str:
        return str(self.value)
