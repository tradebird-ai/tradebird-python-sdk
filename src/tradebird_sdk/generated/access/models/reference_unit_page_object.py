from enum import StrEnum


class ReferenceUnitPageObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
