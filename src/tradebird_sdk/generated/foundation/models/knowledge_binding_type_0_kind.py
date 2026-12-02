from enum import StrEnum


class KnowledgeBindingType0Kind(StrEnum):
    FOLLOW_READY = "follow_ready"

    def __str__(self) -> str:
        return str(self.value)
