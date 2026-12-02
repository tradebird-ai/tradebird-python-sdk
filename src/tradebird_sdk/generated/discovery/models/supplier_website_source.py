from enum import StrEnum


class SupplierWebsiteSource(StrEnum):
    LLMS = "llms"
    UNKNOWN = "unknown"
    WEBSITE_BADGE = "website_badge"
    WEBSITE_CARD = "website_card"
    WEBSITE_CONTACT = "website_contact"
    WEBSITE_FOOTER = "website_footer"

    def __str__(self) -> str:
        return str(self.value)
