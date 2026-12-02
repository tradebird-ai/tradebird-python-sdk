from enum import StrEnum


class MarketplaceCompanySize(StrEnum):
    VALUE_0 = "1-10"
    VALUE_1 = "11-50"
    VALUE_2 = "51-200"
    VALUE_3 = "201-500"
    VALUE_4 = "501-1,000"
    VALUE_5 = "1,001-5,000"
    VALUE_6 = "5,001-10,000"
    VALUE_7 = "10,001+"

    def __str__(self) -> str:
        return str(self.value)
