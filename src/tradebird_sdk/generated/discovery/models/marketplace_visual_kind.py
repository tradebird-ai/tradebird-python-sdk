from enum import StrEnum


class MarketplaceVisualKind(StrEnum):
    IMAGE = "image"
    LOGO = "logo"

    def __str__(self) -> str:
        return str(self.value)
