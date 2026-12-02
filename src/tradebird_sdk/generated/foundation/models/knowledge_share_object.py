from enum import StrEnum


class KnowledgeShareObject(StrEnum):
    KNOWLEDGE_SHARE = "knowledge_share"

    def __str__(self) -> str:
        return str(self.value)
