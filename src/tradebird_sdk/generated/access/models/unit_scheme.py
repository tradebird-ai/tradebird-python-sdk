from enum import StrEnum


class UnitScheme(StrEnum):
    TRADEBIRD = "tradebird"
    UCUM = "ucum"
    UNECE_REC20 = "unece_rec20"

    def __str__(self) -> str:
        return str(self.value)
