from enum import StrEnum


class InspectionMapEdgeBasis(StrEnum):
    DECLARED = "declared"
    OBSERVED = "observed"

    def __str__(self) -> str:
        return str(self.value)
