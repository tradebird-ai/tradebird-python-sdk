from enum import StrEnum


class CustomerRecordKind(StrEnum):
    COMPANY = "company"
    CONTACT = "contact"

    def __str__(self) -> str:
        return str(self.value)
