from enum import StrEnum


class MarketplaceMarketMapCoverageKind(StrEnum):
    COMPREHENSIVE = "comprehensive"
    REPRESENTATIVE = "representative"
    REVIEWED_SUBSET = "reviewed_subset"

    def __str__(self) -> str:
        return str(self.value)
