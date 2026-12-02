from enum import StrEnum


class CodingToolDetailState(StrEnum):
    CODING_TOOL_ERROR = "error"
    CODING_TOOL_RUNNING = "running"
    CODING_TOOL_SUCCEEDED = "succeeded"

    def __str__(self) -> str:
        return str(self.value)
