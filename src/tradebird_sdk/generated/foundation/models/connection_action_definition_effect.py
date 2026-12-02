from enum import StrEnum


class ConnectionActionDefinitionEffect(StrEnum):
    DRAFT = "draft"
    READ = "read"
    UNCLASSIFIED = "unclassified"

    def __str__(self) -> str:
        return str(self.value)
