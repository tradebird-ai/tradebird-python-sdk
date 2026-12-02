from enum import StrEnum


class ChatModelChoiceProvider(StrEnum):
    ANTHROPIC = "anthropic"
    GOOGLE = "google"

    def __str__(self) -> str:
        return str(self.value)
