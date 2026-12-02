from enum import StrEnum


class KnowledgeVersionFileObject(StrEnum):
    KNOWLEDGE_VERSION_FILE = "knowledge_version_file"

    def __str__(self) -> str:
        return str(self.value)
