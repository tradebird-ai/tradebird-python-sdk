from enum import StrEnum


class ApprovalRequestObject(StrEnum):
    APPROVAL_REQUEST = "approval_request"

    def __str__(self) -> str:
        return str(self.value)
