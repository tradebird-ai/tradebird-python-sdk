from enum import StrEnum


class ApprovalAction(StrEnum):
    SEND_SHARED_MESSAGE = "send_shared_message"
    SEND_VENDOR_BRIEF = "send_vendor_brief"
    SHARE_CLARIFICATION_ANSWER = "share_clarification_answer"
    SHARE_KNOWLEDGE = "share_knowledge"

    def __str__(self) -> str:
        return str(self.value)
