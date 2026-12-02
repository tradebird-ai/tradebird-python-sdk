from enum import StrEnum


class SellerMediaKind(StrEnum):
    DOCUMENT = "document"
    IMAGE = "image"
    LOGO = "logo"

    def __str__(self) -> str:
        return str(self.value)
