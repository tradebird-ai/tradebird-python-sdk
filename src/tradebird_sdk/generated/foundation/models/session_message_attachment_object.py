from enum import StrEnum


class SessionMessageAttachmentObject(StrEnum):
    SESSION_MESSAGE_ATTACHMENT = "session_message_attachment"

    def __str__(self) -> str:
        return str(self.value)
