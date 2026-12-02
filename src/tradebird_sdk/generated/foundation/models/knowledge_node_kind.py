from enum import StrEnum


class KnowledgeNodeKind(StrEnum):
    FILE = "file"
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
