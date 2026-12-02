from enum import StrEnum


class SubmitCodingRequestWorkflow(StrEnum):
    SALES_SHAPING = "sales_shaping"

    def __str__(self) -> str:
        return str(self.value)
