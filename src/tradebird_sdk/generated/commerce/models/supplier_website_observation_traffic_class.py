from enum import StrEnum


class SupplierWebsiteObservationTrafficClass(StrEnum):
    CRAWLER = "crawler"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
