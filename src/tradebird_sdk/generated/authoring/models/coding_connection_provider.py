from enum import StrEnum


class CodingConnectionProvider(StrEnum):
    CLAUDE = "claude"

    def __str__(self) -> str:
        return str(self.value)
