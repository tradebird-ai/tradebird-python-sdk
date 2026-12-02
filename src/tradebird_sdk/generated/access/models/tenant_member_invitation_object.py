from enum import StrEnum


class TenantMemberInvitationObject(StrEnum):
    TENANT_MEMBER_INVITATION = "tenant_member_invitation"

    def __str__(self) -> str:
        return str(self.value)
