from enum import StrEnum


class GetAgentInspectionMapRelationKind(StrEnum):
    CHILDREN = "children"
    CONNECTIONS = "connections"
    OPERATIONS = "operations"
    SOURCES = "sources"

    def __str__(self) -> str:
        return str(self.value)
