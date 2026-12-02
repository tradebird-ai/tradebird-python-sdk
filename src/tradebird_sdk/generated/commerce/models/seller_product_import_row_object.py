from enum import StrEnum


class SellerProductImportRowObject(StrEnum):
    SELLER_PRODUCT_IMPORT_ROW = "seller_product_import_row"

    def __str__(self) -> str:
        return str(self.value)
