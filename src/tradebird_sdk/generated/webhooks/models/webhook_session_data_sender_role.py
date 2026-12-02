from enum import StrEnum


class WebhookSessionDataSenderRole(StrEnum):
    BUYER = "buyer"
    SUPPLIER = "supplier"

    def __str__(self) -> str:
        return str(self.value)
