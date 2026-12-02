from enum import StrEnum


class WorkspaceCloseConfirmation(StrEnum):
    DELETE = "DELETE"

    def __str__(self) -> str:
        return str(self.value)
