from enum import StrEnum


class SourceSelectionKind(StrEnum):
    CONNECTION = "connection"
    WEBSITE = "website"

    def __str__(self) -> str:
        return str(self.value)
