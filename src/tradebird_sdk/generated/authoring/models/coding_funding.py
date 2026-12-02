from enum import StrEnum


class CodingFunding(StrEnum):
    PERSONAL = "personal"
    TRADEBIRD = "tradebird"

    def __str__(self) -> str:
        return str(self.value)
