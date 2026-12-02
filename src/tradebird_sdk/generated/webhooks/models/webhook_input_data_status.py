from enum import StrEnum


class WebhookInputDataStatus(StrEnum):
    RESOLVED = "resolved"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
