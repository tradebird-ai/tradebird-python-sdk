from enum import StrEnum


class SellerLocationPublicRepresentation(StrEnum):
    FULL_ADDRESS = "full_address"
    LOCALITY = "locality"
    SERVICE_AREA = "service_area"

    def __str__(self) -> str:
        return str(self.value)
