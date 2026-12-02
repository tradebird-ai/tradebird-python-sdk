from enum import StrEnum


class WorkBuyerAssessmentReceiptDecision(StrEnum):
    NOT_FIT = "not_fit"
    QUALIFIED = "qualified"
    UNCERTAIN = "uncertain"

    def __str__(self) -> str:
        return str(self.value)
