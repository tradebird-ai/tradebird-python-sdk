from enum import StrEnum


class SellerProfileDraftState(StrEnum):
    MATCHES_CURRENT = "matches_current"
    UNAVAILABLE = "unavailable"
    UNPUBLISHED_CHANGES = "unpublished_changes"

    def __str__(self) -> str:
        return str(self.value)
