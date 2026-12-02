from enum import StrEnum


class BuyingSpaceWorkspaceObject(StrEnum):
    BUYING_SPACE_WORKSPACE = "buying_space_workspace"

    def __str__(self) -> str:
        return str(self.value)
