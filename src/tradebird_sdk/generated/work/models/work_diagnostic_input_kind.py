from enum import StrEnum


class WorkDiagnosticInputKind(StrEnum):
    MODEL = "model"
    TOOL = "tool"

    def __str__(self) -> str:
        return str(self.value)
