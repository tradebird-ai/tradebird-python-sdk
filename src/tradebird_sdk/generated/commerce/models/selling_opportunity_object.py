from enum import StrEnum


class SellingOpportunityObject(StrEnum):
    SELLING_OPPORTUNITY = "selling_opportunity"

    def __str__(self) -> str:
        return str(self.value)
