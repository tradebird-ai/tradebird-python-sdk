from enum import StrEnum


class MarketplaceSellerProfileHighlightCode(StrEnum):
    COMPANY_SIZE = "company_size"
    CREDENTIAL = "credential"
    FOUNDED = "founded"
    LOCATION = "location"
    OFFERING = "offering"

    def __str__(self) -> str:
        return str(self.value)
