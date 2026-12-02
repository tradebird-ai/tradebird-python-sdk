from enum import StrEnum


class SellerOfferingSourceKind(StrEnum):
    AGENT = "agent"
    IMPORTER = "importer"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
