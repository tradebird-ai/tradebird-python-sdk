from enum import StrEnum


class AssistantConversationPageObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
