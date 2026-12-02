from enum import StrEnum


class MarketplaceMarketMapView(StrEnum):
    GEOGRAPHY = "geography"
    LIST = "list"
    SEGMENTS = "segments"

    def __str__(self) -> str:
        return str(self.value)
