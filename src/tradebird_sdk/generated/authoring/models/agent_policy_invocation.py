from enum import StrEnum


class AgentPolicyInvocation(StrEnum):
    SELECTED = "selected"
    WORKSPACE = "workspace"

    def __str__(self) -> str:
        return str(self.value)
