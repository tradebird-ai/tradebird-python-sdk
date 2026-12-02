from enum import StrEnum


class CompanyKeyResourceAccessAccessLevel(StrEnum):
    MANAGE = "manage"
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
