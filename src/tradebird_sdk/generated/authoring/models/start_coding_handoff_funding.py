from enum import StrEnum


class StartCodingHandoffFunding(StrEnum):
    API = "api"
    SUBSCRIPTION = "subscription"

    def __str__(self) -> str:
        return str(self.value)
