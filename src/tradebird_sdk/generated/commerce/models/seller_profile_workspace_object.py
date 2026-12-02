from enum import StrEnum


class SellerProfileWorkspaceObject(StrEnum):
    SELLER_PROFILE_WORKSPACE = "seller_profile_workspace"

    def __str__(self) -> str:
        return str(self.value)
