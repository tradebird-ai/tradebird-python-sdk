from enum import StrEnum


class SellerProfilePreviewObject(StrEnum):
    SELLER_PROFILE_PREVIEW = "seller_profile_preview"

    def __str__(self) -> str:
        return str(self.value)
