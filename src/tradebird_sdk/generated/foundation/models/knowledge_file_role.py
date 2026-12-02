from enum import StrEnum


class KnowledgeFileRole(StrEnum):
    ATTACHMENT = "attachment"
    EXPORT = "export"
    PRIMARY = "primary"
    SOURCE_COPY = "source_copy"

    def __str__(self) -> str:
        return str(self.value)
