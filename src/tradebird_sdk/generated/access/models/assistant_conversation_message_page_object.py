from enum import StrEnum


class AssistantConversationMessagePageObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
