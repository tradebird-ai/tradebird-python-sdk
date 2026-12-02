from enum import StrEnum


class PublishedSellerProofKind(StrEnum):
    CUSTOMER_CASE = "customer_case"
    SELECTED_WORK = "selected_work"

    def __str__(self) -> str:
        return str(self.value)
