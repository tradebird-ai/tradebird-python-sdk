from enum import StrEnum


class UnitObject(StrEnum):
    UNIT = "unit"

    def __str__(self) -> str:
        return str(self.value)
