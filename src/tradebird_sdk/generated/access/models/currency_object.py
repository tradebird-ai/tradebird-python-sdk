from enum import StrEnum


class CurrencyObject(StrEnum):
    CURRENCY = "currency"

    def __str__(self) -> str:
        return str(self.value)
