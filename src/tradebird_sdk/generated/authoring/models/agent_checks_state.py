from enum import StrEnum


class AgentChecksState(StrEnum):
    NEEDED = "needed"
    NEEDS_ATTENTION = "needs_attention"
    PASSED = "passed"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
