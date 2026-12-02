from enum import StrEnum


class WorkspaceAccessActorKind(StrEnum):
    BROWSER_USER = "browser_user"
    COMPANY_KEY = "company_key"
    DELEGATED_USER = "delegated_user"
    PERSONAL_KEY = "personal_key"

    def __str__(self) -> str:
        return str(self.value)
