from enum import StrEnum


class AccessSubject(StrEnum):
    COMPANY = "company"
    GROUP = "group"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
