from enum import StrEnum


class AgentProjectOperationKind(StrEnum):
    BUILD = "build"
    CHECK = "check"
    DELETE = "delete"
    PREVIEW = "preview"
    PUBLISH = "publish"

    def __str__(self) -> str:
        return str(self.value)
