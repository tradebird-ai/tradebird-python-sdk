from enum import StrEnum


class ProductSearchCacheStatus(StrEnum):
    BYPASSED = "bypassed"
    DISABLED = "disabled"
    HIT = "hit"
    MISS = "miss"
    REFRESHED = "refreshed"
    STALE = "stale"

    def __str__(self) -> str:
        return str(self.value)
