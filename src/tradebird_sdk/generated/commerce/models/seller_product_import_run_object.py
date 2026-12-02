from enum import StrEnum


class SellerProductImportRunObject(StrEnum):
    SELLER_PRODUCT_IMPORT_RUN = "seller_product_import_run"

    def __str__(self) -> str:
        return str(self.value)
