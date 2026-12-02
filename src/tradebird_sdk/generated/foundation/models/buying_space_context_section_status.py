from enum import StrEnum


class BuyingSpaceContextSectionStatus(StrEnum):
    ACTIVE = "active"
    DONE = "done"
    EMPTY = "empty"
    NEEDS_ATTENTION = "needs_attention"

    def __str__(self) -> str:
        return str(self.value)
