from enum import StrEnum


class MarketplaceMarketMapLocationPrecision(StrEnum):
    APPROXIMATE = "approximate"
    EXACT = "exact"

    def __str__(self) -> str:
        return str(self.value)
