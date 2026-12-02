from enum import StrEnum


class MarketplaceCompanyRemovalStatus(StrEnum):
    APPLIED = "applied"
    PENDING_EMAIL_VERIFICATION = "pending_email_verification"

    def __str__(self) -> str:
        return str(self.value)
