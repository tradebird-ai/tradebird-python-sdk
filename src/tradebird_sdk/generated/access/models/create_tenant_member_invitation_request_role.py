from enum import StrEnum


class CreateTenantMemberInvitationRequestRole(StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def __str__(self) -> str:
        return str(self.value)
