from enum import StrEnum


class InspectionMapNodeKind(StrEnum):
    AGENT = "agent"
    CONNECTION = "connection"
    OPERATION = "operation"
    SOURCE = "source"
    WORK = "work"

    def __str__(self) -> str:
        return str(self.value)
