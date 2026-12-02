from enum import StrEnum


class BuyingSpaceObject(StrEnum):
    BUYING_SPACE = "buying_space"

    def __str__(self) -> str:
        return str(self.value)
