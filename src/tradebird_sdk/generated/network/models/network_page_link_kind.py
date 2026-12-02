from enum import StrEnum


class NetworkPageLinkKind(StrEnum):
    LIVE = "live"
    SNAPSHOT = "snapshot"
    STATIC = "static"

    def __str__(self) -> str:
        return str(self.value)
