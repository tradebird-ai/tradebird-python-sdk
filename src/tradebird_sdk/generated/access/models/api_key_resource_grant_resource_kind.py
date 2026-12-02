from enum import StrEnum


class APIKeyResourceGrantResourceKind(StrEnum):
    AGENT = "agent"
    BUYING_SPACE = "buying_space"
    DOCUMENT = "document"
    KNOWLEDGE = "knowledge"
    KNOWLEDGE_SHARE = "knowledge_share"
    SESSION = "session"

    def __str__(self) -> str:
        return str(self.value)
