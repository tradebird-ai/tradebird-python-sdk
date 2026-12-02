from enum import StrEnum


class KnowledgeBindingType1Kind(StrEnum):
    CORE = "core"
    FIXED = "fixed"

    def __str__(self) -> str:
        return str(self.value)
