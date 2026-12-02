from enum import StrEnum


class ProductSearchOffersResponseObject(StrEnum):
    PRODUCT_SEARCH_OFFERS_RESULT = "product_search_offers_result"

    def __str__(self) -> str:
        return str(self.value)
