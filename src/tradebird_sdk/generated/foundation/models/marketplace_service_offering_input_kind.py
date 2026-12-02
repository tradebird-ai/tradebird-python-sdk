from enum import StrEnum


class MarketplaceServiceOfferingInputKind(StrEnum):
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
