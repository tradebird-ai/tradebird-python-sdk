from enum import StrEnum


class BuyingSpaceSellerLaneStatus(StrEnum):
    ASKED = "asked"
    FOLLOW_UP_RUNNING = "follow_up_running"
    FOUND = "found"
    NEEDS_BUYER = "needs_buyer"
    NOT_FIT = "not_fit"
    PAUSED = "paused"
    READY_TO_ASK = "ready_to_ask"
    REPLIED = "replied"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
