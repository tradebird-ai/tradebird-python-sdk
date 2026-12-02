from enum import StrEnum


class InsightRangePreset(StrEnum):
    CUSTOM = "custom"
    VALUE_0 = "7d"
    VALUE_1 = "30d"

    def __str__(self) -> str:
        return str(self.value)
