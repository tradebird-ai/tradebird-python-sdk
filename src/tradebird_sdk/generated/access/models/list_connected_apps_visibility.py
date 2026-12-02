from enum import StrEnum


class ListConnectedAppsVisibility(StrEnum):
    COMPANY = "company"
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
