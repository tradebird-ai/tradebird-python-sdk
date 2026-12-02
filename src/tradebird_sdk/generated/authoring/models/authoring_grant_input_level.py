from enum import StrEnum


class AuthoringGrantInputLevel(StrEnum):
    MANAGER = "manager"
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
