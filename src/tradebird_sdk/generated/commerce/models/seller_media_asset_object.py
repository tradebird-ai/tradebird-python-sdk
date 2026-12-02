from enum import StrEnum


class SellerMediaAssetObject(StrEnum):
    SELLER_MEDIA_ASSET = "seller_media_asset"

    def __str__(self) -> str:
        return str(self.value)
