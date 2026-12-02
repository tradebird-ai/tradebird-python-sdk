from enum import StrEnum


class SellerProfileExperienceState(StrEnum):
    CONFLICT = "conflict"
    PREPARING_PROFILE = "preparing_profile"
    PUBLISHED = "published"
    READY_TO_PUBLISH = "ready_to_publish"
    REVIEW_LIVE_PROFILE = "review_live_profile"
    SETUP_NEEDED = "setup_needed"
    SETUP_NEEDS_ATTENTION = "setup_needs_attention"
    UNPUBLISHED_CHANGES = "unpublished_changes"
    VERIFY_EMAIL = "verify_email"

    def __str__(self) -> str:
        return str(self.value)
