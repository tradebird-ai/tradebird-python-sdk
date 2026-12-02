from enum import StrEnum


class CodingEventPayloadTopic(StrEnum):
    BUYER_NEEDS = "buyer_needs"
    EXPERIENCE = "experience"
    NEXT_STEP = "next_step"
    OFFER = "offer"
    PLAN = "plan"
    SOURCES = "sources"
    TEAM_HELP = "team_help"

    def __str__(self) -> str:
        return str(self.value)
