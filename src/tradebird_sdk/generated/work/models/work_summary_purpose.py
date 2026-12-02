from enum import StrEnum


class WorkSummaryPurpose(StrEnum):
    AGENT = "agent"
    PREVIEW = "preview"
    TEACH = "teach"

    def __str__(self) -> str:
        return str(self.value)
