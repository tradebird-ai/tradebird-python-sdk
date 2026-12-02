from enum import StrEnum


class AgentSharingItemKind(StrEnum):
    KNOWLEDGE = "knowledge"
    MEDIA = "media"
    PAGE = "page"
    TOOL = "tool"

    def __str__(self) -> str:
        return str(self.value)
