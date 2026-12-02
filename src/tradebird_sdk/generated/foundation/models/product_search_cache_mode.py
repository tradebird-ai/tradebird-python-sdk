from enum import StrEnum


class ProductSearchCacheMode(StrEnum):
    BYPASS = "bypass"
    DEFAULT = "default"
    REFRESH = "refresh"

    def __str__(self) -> str:
        return str(self.value)
