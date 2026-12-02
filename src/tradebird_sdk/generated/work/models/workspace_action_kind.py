from enum import StrEnum


class WorkspaceActionKind(StrEnum):
    DELIVER = "deliver"
    IMAGE = "image"
    IMPORT_DOCUMENT = "import_document"
    IMPORT_FILE = "import_file"
    IMPORT_RESULT = "import_result"
    INSTALL = "install"
    RUN = "run"
    SAVE = "save"

    def __str__(self) -> str:
        return str(self.value)
