from enum import StrEnum


class PendingRequestType1Kind(StrEnum):
    APPROVAL = "approval"

    def __str__(self) -> str:
        return str(self.value)
