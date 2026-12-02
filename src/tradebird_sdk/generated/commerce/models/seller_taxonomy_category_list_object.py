from enum import StrEnum


class SellerTaxonomyCategoryListObject(StrEnum):
    SELLER_TAXONOMY_CATEGORY_LIST = "seller_taxonomy_category_list"

    def __str__(self) -> str:
        return str(self.value)
