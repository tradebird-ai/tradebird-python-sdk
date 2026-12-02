from enum import StrEnum


class SellerTaxonomyAssignmentObject(StrEnum):
    SELLER_TAXONOMY_ASSIGNMENT = "seller_taxonomy_assignment"

    def __str__(self) -> str:
        return str(self.value)
