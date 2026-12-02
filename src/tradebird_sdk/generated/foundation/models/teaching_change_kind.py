from enum import StrEnum


class TeachingChangeKind(StrEnum):
    INSTRUCTIONS = "instructions"

    def __str__(self) -> str:
        return str(self.value)
