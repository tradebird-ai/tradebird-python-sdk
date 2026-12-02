from enum import StrEnum


class AgentCheckCaseAssessment(StrEnum):
    FAILED = "failed"
    INCOMPLETE = "incomplete"
    PASSED = "passed"

    def __str__(self) -> str:
        return str(self.value)
