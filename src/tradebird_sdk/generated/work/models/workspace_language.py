from enum import StrEnum


class WorkspaceLanguage(StrEnum):
    PYTHON = "python"
    SHELL = "shell"

    def __str__(self) -> str:
        return str(self.value)
