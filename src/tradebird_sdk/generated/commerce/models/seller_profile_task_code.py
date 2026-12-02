from enum import StrEnum


class SellerProfileTaskCode(StrEnum):
    ADD_COVER_IMAGE = "add_cover_image"
    ADD_DESCRIPTION_OR_LISTING = "add_description_or_listing"
    ADD_DISPLAY_NAME = "add_display_name"
    ADD_LOCATION = "add_location"
    ADD_LOGO = "add_logo"
    ADD_PRODUCT_OR_SERVICE = "add_product_or_service"
    ADD_TAGLINE = "add_tagline"
    CONNECT_COMPANY = "connect_company"
    RESOLVE_COMPANY_CONFLICT = "resolve_company_conflict"

    def __str__(self) -> str:
        return str(self.value)
