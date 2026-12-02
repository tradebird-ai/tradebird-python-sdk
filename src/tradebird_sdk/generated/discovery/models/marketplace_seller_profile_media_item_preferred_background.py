from enum import StrEnum


class MarketplaceSellerProfileMediaItemPreferredBackground(StrEnum):
    DARK = "dark"
    LIGHT = "light"

    def __str__(self) -> str:
        return str(self.value)
