from enum import StrEnum


class AgentValidationIssueCode(StrEnum):
    INVALID = "invalid"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
