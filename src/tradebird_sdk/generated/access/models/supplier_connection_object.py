from enum import StrEnum


class SupplierConnectionObject(StrEnum):
    ORG_CONNECTION = "org_connection"

    def __str__(self) -> str:
        return str(self.value)
