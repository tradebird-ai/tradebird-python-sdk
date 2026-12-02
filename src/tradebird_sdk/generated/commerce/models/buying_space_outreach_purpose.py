from enum import StrEnum


class BuyingSpaceOutreachPurpose(StrEnum):
    FOLLOW_UP = "follow_up"
    INITIAL_OUTREACH = "initial_outreach"

    def __str__(self) -> str:
        return str(self.value)
