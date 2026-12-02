from enum import StrEnum


class AgentModelFunding(StrEnum):
    COMPANY = "company"
    CUSTOMER_KEY = "customer_key"
    DIRECT = "direct"

    def __str__(self) -> str:
        return str(self.value)
