from enum import StrEnum


class SellerAttributeValueSourceKind(StrEnum):
    AGENT = "agent"
    IMPORTER = "importer"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
