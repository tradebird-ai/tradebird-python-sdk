from enum import StrEnum


class CodingEventPayloadWorkflow(StrEnum):
    SALES_SHAPING = "sales_shaping"

    def __str__(self) -> str:
        return str(self.value)
