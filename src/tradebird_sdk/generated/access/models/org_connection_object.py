from enum import StrEnum


class OrgConnectionObject(StrEnum):
    ORG_CONNECTION = "org_connection"

    def __str__(self) -> str:
        return str(self.value)
