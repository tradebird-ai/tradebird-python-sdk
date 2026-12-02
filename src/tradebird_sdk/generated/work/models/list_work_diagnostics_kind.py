from enum import StrEnum


class ListWorkDiagnosticsKind(StrEnum):
    MODEL = "model"
    TOOL = "tool"

    def __str__(self) -> str:
        return str(self.value)
