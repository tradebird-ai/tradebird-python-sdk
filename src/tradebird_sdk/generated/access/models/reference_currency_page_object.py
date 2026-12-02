from enum import StrEnum


class ReferenceCurrencyPageObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
