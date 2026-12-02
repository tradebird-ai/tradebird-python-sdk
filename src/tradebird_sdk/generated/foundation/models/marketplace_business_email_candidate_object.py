from enum import StrEnum


class MarketplaceBusinessEmailCandidateObject(StrEnum):
    MARKETPLACE_BUSINESS_EMAIL_CANDIDATE = "marketplace_business_email_candidate"

    def __str__(self) -> str:
        return str(self.value)
