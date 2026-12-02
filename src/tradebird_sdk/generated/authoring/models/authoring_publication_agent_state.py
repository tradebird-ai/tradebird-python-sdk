from enum import StrEnum


class AuthoringPublicationAgentState(StrEnum):
    BLOCKED = "blocked"
    FAILED = "failed"
    PUBLISHED = "published"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
