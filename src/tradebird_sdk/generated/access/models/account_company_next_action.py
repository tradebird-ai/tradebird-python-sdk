from enum import StrEnum


class AccountCompanyNextAction(StrEnum):
    CONNECT_COMPANY = "connect_company"

    def __str__(self) -> str:
        return str(self.value)
