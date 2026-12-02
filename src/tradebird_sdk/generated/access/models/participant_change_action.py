from enum import StrEnum


class ParticipantChangeAction(StrEnum):
    ADD = "add"
    RECOVER = "recover"
    REMOVE = "remove"

    def __str__(self) -> str:
        return str(self.value)
