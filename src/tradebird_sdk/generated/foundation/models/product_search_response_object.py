from enum import StrEnum


class ProductSearchResponseObject(StrEnum):
    PRODUCT_SEARCH_RESULT = "product_search_result"

    def __str__(self) -> str:
        return str(self.value)
