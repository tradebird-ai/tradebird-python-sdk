from enum import StrEnum


class BuyingSpaceSellerReadiness(StrEnum):
    AGENT_OFF = "agent_off"
    AGENT_READY = "agent_ready"
    INVITE_NEEDED = "invite_needed"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
