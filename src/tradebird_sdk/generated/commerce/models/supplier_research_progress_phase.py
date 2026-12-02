from enum import StrEnum


class SupplierResearchProgressPhase(StrEnum):
    CHECKING = "checking"
    DRAFTING = "drafting"
    PHOTOS = "photos"
    READING = "reading"
    RESEARCHING = "researching"

    def __str__(self) -> str:
        return str(self.value)
