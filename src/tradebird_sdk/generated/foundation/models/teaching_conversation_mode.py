from enum import StrEnum


class TeachingConversationMode(StrEnum):
    PREVIEW = "preview"
    TEACH = "teach"

    def __str__(self) -> str:
        return str(self.value)
