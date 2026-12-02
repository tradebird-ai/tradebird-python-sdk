from enum import StrEnum


class DocumentUploadOptionsKnowledgeRootKind(StrEnum):
    AGENT = "agent"
    COMPANY = "company"
    PERSONAL = "personal"

    def __str__(self) -> str:
        return str(self.value)
