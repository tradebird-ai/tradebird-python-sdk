from enum import StrEnum


class KnowledgeRootKind(StrEnum):
    AGENT = "agent"
    COMPANY = "company"
    PERSONAL = "personal"

    def __str__(self) -> str:
        return str(self.value)
