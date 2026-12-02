from enum import StrEnum


class ProductSearchOffersResponseProvider(StrEnum):
    SEARCHAPI = "searchapi"

    def __str__(self) -> str:
        return str(self.value)
