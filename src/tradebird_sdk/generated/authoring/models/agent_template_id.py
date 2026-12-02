from enum import StrEnum


class AgentTemplateId(StrEnum):
    SALES = "sales"

    def __str__(self) -> str:
        return str(self.value)
