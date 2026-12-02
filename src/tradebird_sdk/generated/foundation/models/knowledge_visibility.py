from enum import StrEnum


class KnowledgeVisibility(StrEnum):
    PERSONAL = "personal"
    SHARED = "shared"
    TENANT = "tenant"

    def __str__(self) -> str:
        return str(self.value)
