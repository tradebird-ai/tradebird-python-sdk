from enum import StrEnum


class AgentRunSessionOutputStatus(StrEnum):
    BLOCKED = "blocked"
    DRAFTED = "drafted"
    FAILED = "failed"
    GAP_CREATED = "gap_created"
    PENDING = "pending"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
