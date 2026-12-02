from enum import StrEnum


class KnowledgeRelationship(StrEnum):
    PRIMARY = "primary"
    RESULT = "result"
    SOURCE = "source"
    SUPPORTING = "supporting"

    def __str__(self) -> str:
        return str(self.value)
