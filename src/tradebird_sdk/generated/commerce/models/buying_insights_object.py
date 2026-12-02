from enum import StrEnum


class BuyingInsightsObject(StrEnum):
    BUYING_INSIGHTS = "buying_insights"

    def __str__(self) -> str:
        return str(self.value)
