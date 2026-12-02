from enum import StrEnum


class ApprovalActionFamily(StrEnum):
    COMMIT = "commit"
    SEND = "send"
    SHARE = "share"
    SUBMIT = "submit"

    def __str__(self) -> str:
        return str(self.value)
