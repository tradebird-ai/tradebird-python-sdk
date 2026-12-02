from enum import StrEnum


class NetworkFeedbackViewSurface(StrEnum):
    API = "api"
    MCP = "mcp"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
