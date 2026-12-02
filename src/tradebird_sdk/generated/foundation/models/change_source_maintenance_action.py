from enum import StrEnum


class ChangeSourceMaintenanceAction(StrEnum):
    DISCONNECT = "disconnect"
    PAUSE = "pause"
    RESUME = "resume"

    def __str__(self) -> str:
        return str(self.value)
