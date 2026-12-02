from enum import StrEnum


class ProductSearchSort(StrEnum):
    PRICE_HIGH_TO_LOW = "price_high_to_low"
    PRICE_LOW_TO_HIGH = "price_low_to_high"
    RATING = "rating"
    RELEVANCE = "relevance"

    def __str__(self) -> str:
        return str(self.value)
