from enum import StrEnum


class ReceivedKnowledgeShareObject(StrEnum):
    KNOWLEDGE_SHARE = "knowledge_share"

    def __str__(self) -> str:
        return str(self.value)
