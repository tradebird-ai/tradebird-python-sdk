from enum import StrEnum


class CompanyCreditReceiptState(StrEnum):
    DISPATCHED = "dispatched"
    RELEASED = "released"
    RESERVED = "reserved"
    SETTLED = "settled"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
