from enum import StrEnum


class SellerProductImportRowAction(StrEnum):
    CREATE_MEDIA = "create_media"
    CREATE_PRODUCT = "create_product"
    CREATE_VARIANT = "create_variant"
    ERROR = "error"
    SKIP = "skip"
    UPDATE_PRODUCT = "update_product"
    UPDATE_VARIANT = "update_variant"

    def __str__(self) -> str:
        return str(self.value)
