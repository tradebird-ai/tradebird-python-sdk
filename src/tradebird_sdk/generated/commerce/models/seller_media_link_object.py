from enum import StrEnum


class SellerMediaLinkObject(StrEnum):
    SELLER_MEDIA_LINK = "seller_media_link"

    def __str__(self) -> str:
        return str(self.value)
