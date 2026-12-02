from enum import StrEnum


class SellerProfilePreparationState(StrEnum):
    ABSENT = "absent"
    FAILED = "failed"
    PREPARING = "preparing"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
