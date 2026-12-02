from enum import StrEnum


class WebhookSessionDataStatus(StrEnum):
    RECEIVED = "received"

    def __str__(self) -> str:
        return str(self.value)
