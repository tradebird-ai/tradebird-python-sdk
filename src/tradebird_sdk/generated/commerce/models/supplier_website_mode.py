from enum import StrEnum


class SupplierWebsiteMode(StrEnum):
    AGENT_DISCOVERY = "agent_discovery"
    CONTACT_INVITATION = "contact_invitation"

    def __str__(self) -> str:
        return str(self.value)
