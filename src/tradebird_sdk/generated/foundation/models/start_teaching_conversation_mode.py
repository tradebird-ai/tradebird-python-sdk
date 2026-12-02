from enum import StrEnum


class StartTeachingConversationMode(StrEnum):
    PREVIEW = "preview"
    TEACH = "teach"

    def __str__(self) -> str:
        return str(self.value)
