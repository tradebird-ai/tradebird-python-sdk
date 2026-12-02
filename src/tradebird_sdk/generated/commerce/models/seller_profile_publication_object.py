from enum import StrEnum


class SellerProfilePublicationObject(StrEnum):
    SELLER_PROFILE_PUBLICATION = "seller_profile_publication"

    def __str__(self) -> str:
        return str(self.value)
