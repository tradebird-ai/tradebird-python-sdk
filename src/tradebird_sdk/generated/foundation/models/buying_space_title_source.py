from enum import StrEnum


class BuyingSpaceTitleSource(StrEnum):
    AGENT = "agent"
    SYSTEM = "system"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
