from enum import StrEnum


class SellerProductImportSourceSystem(StrEnum):
    SHOPIFY_CSV = "shopify_csv"
    TRADEBIRD_CSV = "tradebird_csv"
    UNKNOWN_CSV = "unknown_csv"
    WOOCOMMERCE_CSV = "woocommerce_csv"

    def __str__(self) -> str:
        return str(self.value)
