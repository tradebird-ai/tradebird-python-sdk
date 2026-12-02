from enum import StrEnum


class GetWorkMapRelationKind(StrEnum):
    CHILDREN = "children"
    CONNECTIONS = "connections"
    OPERATIONS = "operations"
    SOURCES = "sources"

    def __str__(self) -> str:
        return str(self.value)
