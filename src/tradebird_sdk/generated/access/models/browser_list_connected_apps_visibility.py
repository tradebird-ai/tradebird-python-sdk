from enum import StrEnum


class BrowserListConnectedAppsVisibility(StrEnum):
    COMPANY = "company"
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
