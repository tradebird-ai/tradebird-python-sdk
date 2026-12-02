from enum import StrEnum


class SellerProfileOwnershipState(StrEnum):
    CLAIMED = "claimed"
    CLAIM_PENDING = "claim_pending"
    CONFLICT = "conflict"
    UNCONNECTED = "unconnected"

    def __str__(self) -> str:
        return str(self.value)
