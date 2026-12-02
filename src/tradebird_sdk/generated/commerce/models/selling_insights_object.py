from enum import StrEnum


class SellingInsightsObject(StrEnum):
    SELLING_INSIGHTS = "selling_insights"

    def __str__(self) -> str:
        return str(self.value)
