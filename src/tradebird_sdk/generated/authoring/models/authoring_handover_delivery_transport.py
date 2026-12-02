from enum import StrEnum


class AuthoringHandoverDeliveryTransport(StrEnum):
    CHANNEL = "channel"
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
