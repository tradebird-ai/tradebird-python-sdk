from enum import StrEnum


class ListCustomerRecordsKind(StrEnum):
    COMPANY = "company"
    CONTACT = "contact"

    def __str__(self) -> str:
        return str(self.value)
