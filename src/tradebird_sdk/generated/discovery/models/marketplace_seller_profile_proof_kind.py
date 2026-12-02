from enum import StrEnum


class MarketplaceSellerProfileProofKind(StrEnum):
    AWARD = "award"
    CERTIFICATION = "certification"
    CUSTOMER_CASE = "customer_case"
    MEMBERSHIP = "membership"
    OPERATING_CREDENTIAL = "operating_credential"
    REFERENCE = "reference"
    SELECTED_WORK = "selected_work"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
