from enum import StrEnum


class SellerProfilePublicationSnapshotKind(StrEnum):
    PUBLISHED_SELLER_PROFILE = "published_seller_profile"

    def __str__(self) -> str:
        return str(self.value)
