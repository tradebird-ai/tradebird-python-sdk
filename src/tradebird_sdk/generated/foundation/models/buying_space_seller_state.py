from enum import StrEnum


class BuyingSpaceSellerState(StrEnum):
    CANCELLED = "cancelled"
    CONNECTED = "connected"
    DECLINED = "declined"
    EXPIRED = "expired"
    INVITE_PENDING = "invite_pending"
    SESSION_ACTIVE = "session_active"
    SHORTLISTED = "shortlisted"

    def __str__(self) -> str:
        return str(self.value)
