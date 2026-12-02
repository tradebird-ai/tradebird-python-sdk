from enum import StrEnum


class RecordMarketplaceBusinessEmailCandidateRequestRecipientKind(StrEnum):
    CONTACT = "contact"
    NAMED = "named"
    SALES = "sales"

    def __str__(self) -> str:
        return str(self.value)
