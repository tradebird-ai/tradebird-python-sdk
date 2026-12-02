from enum import StrEnum


class MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1(StrEnum):
    APPROXIMATE = "approximate"
    EXACT = "exact"

    def __str__(self) -> str:
        return str(self.value)
