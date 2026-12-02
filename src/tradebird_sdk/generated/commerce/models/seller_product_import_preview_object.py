from enum import StrEnum


class SellerProductImportPreviewObject(StrEnum):
    SELLER_PRODUCT_IMPORT_PREVIEW = "seller_product_import_preview"

    def __str__(self) -> str:
        return str(self.value)
