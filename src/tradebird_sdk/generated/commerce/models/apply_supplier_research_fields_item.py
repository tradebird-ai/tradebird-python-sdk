from enum import StrEnum


class ApplySupplierResearchFieldsItem(StrEnum):
    COMPANY_SIZE = "company_size"
    DESCRIPTION = "description"
    FOUNDED_YEAR = "founded_year"
    INDUSTRIES = "industries"
    LOCATIONS = "locations"
    MEDIA = "media"
    PUBLIC_CONTENT = "public_content"
    TAGLINE = "tagline"

    def __str__(self) -> str:
        return str(self.value)
