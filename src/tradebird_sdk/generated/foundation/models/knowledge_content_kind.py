from enum import StrEnum


class KnowledgeContentKind(StrEnum):
    FILE = "file"
    MIXED = "mixed"
    SPREADSHEET = "spreadsheet"
    STRUCTURED = "structured"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
