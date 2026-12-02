from enum import StrEnum


class SellerProfilePublicState(StrEnum):
    LIVE = "live"
    NOT_LIVE = "not_live"
    REMOVED = "removed"

    def __str__(self) -> str:
        return str(self.value)
