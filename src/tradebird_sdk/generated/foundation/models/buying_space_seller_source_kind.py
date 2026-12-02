from enum import StrEnum


class BuyingSpaceSellerSourceKind(StrEnum):
    AGENT_RECOMMENDED = "agent_recommended"
    MANUAL = "manual"
    MARKETPLACE_COMPANY = "marketplace_company"

    def __str__(self) -> str:
        return str(self.value)
