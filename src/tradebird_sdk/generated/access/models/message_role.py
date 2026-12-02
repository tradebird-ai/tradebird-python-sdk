from enum import StrEnum


class MessageRole(StrEnum):
    ASSISTANT = "assistant"
    TOOL_RESULT = "tool_result"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
