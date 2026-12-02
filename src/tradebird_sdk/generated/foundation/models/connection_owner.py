from enum import StrEnum


class ConnectionOwner(StrEnum):
    COMPANY = "company"
    PERSONAL = "personal"

    def __str__(self) -> str:
        return str(self.value)
