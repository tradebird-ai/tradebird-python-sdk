from enum import StrEnum


class ResourceAccessLevel(StrEnum):
    MANAGE = "manage"
    MANAGER = "manager"
    NONE = "none"
    READ = "read"
    USE = "use"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
