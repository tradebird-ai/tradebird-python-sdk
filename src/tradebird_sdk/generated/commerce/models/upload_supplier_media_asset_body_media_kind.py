from enum import StrEnum


class UploadSupplierMediaAssetBodyMediaKind(StrEnum):
    IMAGE = "image"
    LOGO = "logo"

    def __str__(self) -> str:
        return str(self.value)
