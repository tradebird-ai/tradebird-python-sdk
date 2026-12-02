from enum import StrEnum


class MarketplaceBusinessEmailCandidateRecipientKind(StrEnum):
    CONTACT = "contact"
    NAMED = "named"
    SALES = "sales"

    def __str__(self) -> str:
        return str(self.value)
