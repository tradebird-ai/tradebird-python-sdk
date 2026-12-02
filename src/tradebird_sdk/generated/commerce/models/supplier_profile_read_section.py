from enum import StrEnum


class SupplierProfileReadSection(StrEnum):
    CAPABILITIES = "capabilities"
    DETAILS = "details"
    PHOTOS = "photos"
    PRODUCTS = "products"
    SERVICES = "services"
    SUMMARY = "summary"

    def __str__(self) -> str:
        return str(self.value)
