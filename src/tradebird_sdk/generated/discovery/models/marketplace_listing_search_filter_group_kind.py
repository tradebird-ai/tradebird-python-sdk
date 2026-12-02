from enum import StrEnum


class MarketplaceListingSearchFilterGroupKind(StrEnum):
    FACET = "facet"
    LOCATION = "location"
    TYPE = "type"

    def __str__(self) -> str:
        return str(self.value)
