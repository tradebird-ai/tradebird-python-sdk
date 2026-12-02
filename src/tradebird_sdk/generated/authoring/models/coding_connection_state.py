from enum import StrEnum


class CodingConnectionState(StrEnum):
    CONNECTED = "connected"
    CONNECTING = "connecting"
    DISCONNECTED = "disconnected"
    DISCONNECTING = "disconnecting"
    EXPIRED = "expired"

    def __str__(self) -> str:
        return str(self.value)
