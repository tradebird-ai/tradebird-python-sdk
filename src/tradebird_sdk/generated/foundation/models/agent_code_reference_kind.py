from enum import StrEnum


class AgentCodeReferenceKind(StrEnum):
    CUSTOM = "custom"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
