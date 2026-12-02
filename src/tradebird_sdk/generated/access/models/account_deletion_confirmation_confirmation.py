from enum import StrEnum


class AccountDeletionConfirmationConfirmation(StrEnum):
    DELETE = "DELETE"

    def __str__(self) -> str:
        return str(self.value)
