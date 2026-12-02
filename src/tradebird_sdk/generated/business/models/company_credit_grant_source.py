from enum import StrEnum


class CompanyCreditGrantSource(StrEnum):
    CORRECTION = "correction"
    FREE = "free"
    PRO = "pro"
    PROMOTION = "promotion"
    PURCHASE = "purchase"

    def __str__(self) -> str:
        return str(self.value)
