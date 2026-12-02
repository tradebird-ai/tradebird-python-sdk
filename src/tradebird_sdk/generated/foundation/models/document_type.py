from enum import StrEnum


class DocumentType(StrEnum):
    AGREEMENT = "agreement"
    BROCHURE = "brochure"
    CERTIFICATE = "certificate"
    INVOICE = "invoice"
    OFFER = "offer"
    OTHER = "other"
    PRICE_LIST = "price_list"
    PURCHASE_ORDER = "purchase_order"
    REPORT = "report"
    SPECIFICATION = "specification"

    def __str__(self) -> str:
        return str(self.value)
