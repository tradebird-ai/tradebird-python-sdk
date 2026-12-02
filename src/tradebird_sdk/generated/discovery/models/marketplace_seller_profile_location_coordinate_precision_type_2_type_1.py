from enum import StrEnum


class MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1(StrEnum):
    APPROXIMATE = "approximate"
    EXACT = "exact"

    def __str__(self) -> str:
        return str(self.value)
