from enum import StrEnum


class AgentConnectionRequirementOwner(StrEnum):
    COMPANY = "company"
    PERSONAL = "personal"

    def __str__(self) -> str:
        return str(self.value)
