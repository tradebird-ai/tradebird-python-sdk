from enum import StrEnum


class CodingConnectionFunding(StrEnum):
    API = "api"
    SUBSCRIPTION = "subscription"

    def __str__(self) -> str:
        return str(self.value)
