from enum import StrEnum


class ModelUsageCategoryCategory(StrEnum):
    AGENTS = "agents"
    BUILDING = "building"
    OTHER = "other"
    TESTING = "testing"

    def __str__(self) -> str:
        return str(self.value)
