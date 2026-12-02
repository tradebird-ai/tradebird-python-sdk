from enum import StrEnum


class SellerTaxonomyRelationship(StrEnum):
    APPLICATION = "application"
    CERTIFICATION = "certification"
    INDUSTRY = "industry"
    MATERIAL = "material"
    PRIMARY = "primary"
    RELATED = "related"

    def __str__(self) -> str:
        return str(self.value)
