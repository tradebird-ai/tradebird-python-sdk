from enum import StrEnum


class InsightRangeObject(StrEnum):
    INSIGHT_RANGE = "insight_range"

    def __str__(self) -> str:
        return str(self.value)
