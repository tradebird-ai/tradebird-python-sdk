from enum import StrEnum


class ProductSearchResponseProvider(StrEnum):
    SEARCHAPI = "searchapi"

    def __str__(self) -> str:
        return str(self.value)
