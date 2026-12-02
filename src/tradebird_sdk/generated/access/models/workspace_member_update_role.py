from enum import StrEnum


class WorkspaceMemberUpdateRole(StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def __str__(self) -> str:
        return str(self.value)
