from enum import StrEnum


class AgentRevisionKind(StrEnum):
    PUBLISHED = "published"
    TEST = "test"

    def __str__(self) -> str:
        return str(self.value)
