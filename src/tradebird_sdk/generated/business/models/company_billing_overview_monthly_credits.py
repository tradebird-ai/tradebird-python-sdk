from enum import IntEnum


class CompanyBillingOverviewMonthlyCredits(IntEnum):
    VALUE_10 = 10
    VALUE_100 = 100
    VALUE_200 = 200
    VALUE_400 = 400
    VALUE_800 = 800

    def __str__(self) -> str:
        return str(self.value)
