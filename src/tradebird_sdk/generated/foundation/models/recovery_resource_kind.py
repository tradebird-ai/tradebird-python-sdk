from enum import StrEnum


class RecoveryResourceKind(StrEnum):
    AGENT = "agent"
    KNOWLEDGE = "knowledge"

    def __str__(self) -> str:
        return str(self.value)
