from enum import StrEnum


class SellerProductImportApplyResponseObject(StrEnum):
    SELLER_PRODUCT_IMPORT_APPLY_RESPONSE = "seller_product_import_apply_response"

    def __str__(self) -> str:
        return str(self.value)
