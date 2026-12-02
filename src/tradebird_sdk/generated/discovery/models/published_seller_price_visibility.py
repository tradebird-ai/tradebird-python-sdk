from enum import StrEnum


class PublishedSellerPriceVisibility(StrEnum):
    HIDDEN = "hidden"
    ON_REQUEST = "on_request"
    PUBLIC = "public"
    RANGE = "range"
    STARTING_AT = "starting_at"

    def __str__(self) -> str:
        return str(self.value)
