from enum import StrEnum


class MarketplaceArticleMediaRole(StrEnum):
    INLINE = "inline"
    LEAD = "lead"
    SOCIAL_PREVIEW = "social_preview"

    def __str__(self) -> str:
        return str(self.value)
