from enum import StrEnum


class KnowledgeObject(StrEnum):
    KNOWLEDGE = "knowledge"

    def __str__(self) -> str:
        return str(self.value)
