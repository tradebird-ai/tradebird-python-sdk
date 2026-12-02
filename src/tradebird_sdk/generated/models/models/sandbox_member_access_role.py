from enum import StrEnum


class SandboxMemberAccessRole(StrEnum):
    ADMIN = "admin"
    MEMBER = "member"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
