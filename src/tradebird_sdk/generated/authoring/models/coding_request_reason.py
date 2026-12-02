from enum import StrEnum


class CodingRequestReason(StrEnum):
    ACCESS = "access"
    AUTHENTICATION = "authentication"
    BUDGET = "budget"
    INPUT = "input"
    PROVIDER_LIMIT = "provider_limit"
    RECOVERY = "recovery"
    VALUE_0 = ""

    def __str__(self) -> str:
        return str(self.value)
