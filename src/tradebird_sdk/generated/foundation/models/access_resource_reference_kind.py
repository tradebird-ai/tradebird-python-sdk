from enum import StrEnum


class AccessResourceReferenceKind(StrEnum):
    AGENT = "agent"
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
