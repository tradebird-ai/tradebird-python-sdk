from enum import StrEnum


class AgentCheckCaseKey(StrEnum):
    BUYER_NEEDS = "buyer_needs"
    EXPERIENCE = "experience"
    NEXT_STEP = "next_step"
    OFFER = "offer"
    RESTRICTED = "restricted"
    TEAM_HELP = "team_help"
    UNKNOWN = "unknown"
    UNSUITABLE = "unsuitable"

    def __str__(self) -> str:
        return str(self.value)
