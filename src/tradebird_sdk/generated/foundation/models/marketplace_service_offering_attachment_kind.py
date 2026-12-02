from enum import StrEnum


class MarketplaceServiceOfferingAttachmentKind(StrEnum):
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
