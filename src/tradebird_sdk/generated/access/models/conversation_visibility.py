from enum import StrEnum


class ConversationVisibility(StrEnum):
    PERSONAL = "personal"
    TENANT = "tenant"

    def __str__(self) -> str:
        return str(self.value)
