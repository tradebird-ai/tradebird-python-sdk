from enum import StrEnum


class MarketplaceCompanyClaimStatus(StrEnum):
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    PENDING_EMAIL_VERIFICATION = "pending_email_verification"
    VERIFIED = "verified"

    def __str__(self) -> str:
        return str(self.value)
