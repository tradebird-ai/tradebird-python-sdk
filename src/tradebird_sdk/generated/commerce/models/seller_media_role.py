from enum import StrEnum


class SellerMediaRole(StrEnum):
    GALLERY = "gallery"
    HERO = "hero"
    LOGO = "logo"
    PRODUCT_IMAGE = "product_image"
    SERVICE_IMAGE = "service_image"
    SOURCE = "source"
    VARIANT_IMAGE = "variant_image"

    def __str__(self) -> str:
        return str(self.value)
