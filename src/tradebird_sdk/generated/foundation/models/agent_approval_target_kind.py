from enum import StrEnum


class AgentApprovalTargetKind(StrEnum):
    GROUP = "group"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
