from enum import StrEnum


class MarketplaceListingSearchMode(StrEnum):
    MIXED = "mixed"
    SCOPED_CATEGORY = "scoped_category"

    def __str__(self) -> str:
        return str(self.value)
