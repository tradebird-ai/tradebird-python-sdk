from enum import StrEnum


class InspectionMapEdgeRelationship(StrEnum):
    CONNECTION = "connection"
    DELEGATION = "delegation"
    INVOCATION = "invocation"
    KNOWLEDGE = "knowledge"
    OPERATION = "operation"
    OPERATION_USE = "operation_use"
    SOURCE_USE = "source_use"

    def __str__(self) -> str:
        return str(self.value)
